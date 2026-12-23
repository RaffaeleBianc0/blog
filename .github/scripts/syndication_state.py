import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


# File persistenti committati su main:
# - PENDING: prenotazioni senza conferma, per bloccare la pubblicazione duplicata;
# - LOGS: URL già pubblicati con successo confermato.
PENDING = ".syndication-pending.json"
LOGS = {"mastodon": ".mastodon-sent.txt", "bluesky": ".bluesky-sent.txt"}


def git(*args, cwd=None, check=True):
    """Wrapper Git uniforme: centralizza cattura output ed eccezioni di comando."""
    return subprocess.run(
        ["git", *args], cwd=cwd, text=True, capture_output=True, check=check
    )


def require_current_source():
    """Impone che il run sia ancora sullo stato sorgente attuale di main."""
    sha = os.environ["GITHUB_SHA"]
    ancestor = git("merge-base", "--is-ancestor", sha, "origin/main", check=False)
    if ancestor.returncode != 0:
        raise RuntimeError("Il commit del run non è antenato di main; usare un nuovo run.")
    diff = git(
        "diff", "--quiet", sha, "origin/main", "--", ".",
        ":(exclude).mastodon-sent.txt", ":(exclude).bridgy-sent.txt",
        ":(exclude).bluesky-sent.txt",
        ":(exclude).syndication-pending.json", check=False,
    )
    if diff.returncode != 0:
        raise RuntimeError("La sorgente su main è cambiata; usare un nuovo run.")


def mutate(directory, operation, platform, url):
    """Modifica i registri in una working tree isolata; non ha effetto sul repository reale
    finche il caller non esegue commit e push."""
    directory = Path(directory)
    log = directory / LOGS[platform]
    sent = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
    # Migrazione senza duplicati: i vecchi URL registrati con il nome Bridgy restano
    # considerati già pubblicati su Mastodon.
    if platform == "mastodon":
        legacy_log = directory / ".bridgy-sent.txt"
        if legacy_log.exists():
            sent.extend(line for line in legacy_log.read_text(encoding="utf-8").splitlines()
                        if line not in sent)
    pending_path = directory / PENDING
    pending = json.loads(pending_path.read_text(encoding="utf-8")) if pending_path.exists() else []
    entry = {"platform": platform, "url": url}

    if operation == "reserve":
        # Se l'URL è già in sent, l'invio non viene ripetuto.
        if url in sent:
            return False
        # Una prenotazione esistente indica un errore precedente o un esito incerto:
        # il script deve fermarsi invece di tentare una seconda pubblicazione.
        if entry in pending:
            raise RuntimeError(
                f"Esito incerto per {platform}: {url}. Verificare il social e riconciliare "
                f"{PENDING} prima di rilanciare."
            )
        pending.append(entry)
    else:
        # Complete senza reserve è un caso di stato corrotto e viene segnalato esplicitamente.
        if entry not in pending:
            raise RuntimeError(f"Prenotazione mancante per {platform}: {url}")
        if url not in sent:
            # Un URL resta nel log una sola volta, anche se complete viene chiamato ripetutamente.
            with log.open("a", encoding="utf-8", newline="\n") as output:
                output.write(url + "\n")
        pending.remove(entry)

    pending_path.write_text(
        json.dumps(pending, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return True


def update(operation, platform, url):
    """Crea o completa una prenotazione con push concorrente resiliente."""
    if operation not in {"reserve", "complete"} or platform not in LOGS or not url or "\n" in url:
        raise ValueError("Operazione, piattaforma o URL non valido.")

    # Ripete al massimo cinque volte: ogni tentativo usa origin/main come base più recente.
    for attempt in range(5):
        git("fetch", "origin", "+refs/heads/main:refs/remotes/origin/main")
        if operation == "reserve":
            require_current_source()
        base = git("rev-parse", "origin/main").stdout.strip()
        # Un worktree isolato permette di preparare il commit senza usare lo stato locale del job.
        with tempfile.TemporaryDirectory(prefix="syndication-") as temp:
            worktree = str(Path(temp) / "worktree")
            git("worktree", "add", "--detach", worktree, base)
            try:
                changed = mutate(worktree, operation, platform, url)
                if not changed:
                    return False
                git("add", PENDING, LOGS[platform], cwd=worktree)
                git(
                    "-c", "user.name=github-actions[bot]",
                    "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
                    "commit", "-m", f"chore: {operation} {platform} syndication [skip ci]",
                    cwd=worktree,
                )
                push = git("push", "origin", "HEAD:refs/heads/main", cwd=worktree, check=False)
                if push.returncode == 0:
                    return True
            finally:
                # Rimuove sempre il worktree temporaneo, riuscita o errore che sia.
                git("worktree", "remove", "--force", worktree)
        git("fetch", "origin", "+refs/heads/main:refs/remotes/origin/main")
        # Se origin/main non è avanzata, il push probabilmente è fallito per altro motivo.
        if git("rev-parse", "origin/main").stdout.strip() == base:
            raise RuntimeError(f"Push del registro fallito: {push.stderr.strip()}")
    raise RuntimeError("Push del registro fallito dopo 5 conflitti concorrenti.")


if __name__ == "__main__":
    # Il primo argomento determina reserve/complete; GITHUB_OUTPUT comunica al workflow
    # se una matrice Bluesky deve chiamare realmente l'action social.
    try:
        result = update(*sys.argv[1:])
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
                output.write(f"publish={'true' if result else 'false'}\n")
        print("Prenotazione/registrazione completata." if result else "Post già registrato; invio saltato.")
    except (ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f"Errore stato syndication: {error}", file=sys.stderr)
        sys.exit(1)
