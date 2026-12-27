import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import call, patch

import publish_mastodon


# Test usa un remote Git bare temporaneo, così state.py viene esercitato con push e
# worktree reali senza cambiare il repository e senza chiamare i social.
SCRIPT = Path(__file__).with_name("syndication_state.py")
spec = importlib.util.spec_from_file_location("syndication_state", SCRIPT)
state = importlib.util.module_from_spec(spec)
spec.loader.exec_module(state)
spec = importlib.util.spec_from_file_location(
    "prepare_bluesky", Path(__file__).with_name("prepare_bluesky.py")
)
prepare_bluesky = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prepare_bluesky)


class SyndicationStateTest(unittest.TestCase):
    def setUp(self):
        # Ogni test parte da un repository isolato con log vuoti e main iniziale.
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.remote = self.root / "remote.git"
        self.repo = self.root / "repo"
        self.run_git("init", "--bare", str(self.remote), cwd=self.root)
        self.run_git("clone", str(self.remote), str(self.repo), cwd=self.root)
        self.run_git("checkout", "-b", "main")
        self.run_git("config", "user.name", "Test")
        self.run_git("config", "user.email", "test@example.invalid")
        for name in state.LOGS.values():
            (self.repo / name).write_text("", encoding="utf-8")
        (self.repo / "source.txt").write_text("v1", encoding="utf-8")
        self.run_git("add", ".")
        self.run_git("commit", "-m", "initial")
        self.run_git("push", "origin", "main")
        self.sha = self.run_git("rev-parse", "HEAD").strip()
        self.previous = Path.cwd()
        os.chdir(self.repo)
        self.env = patch.dict(os.environ, {"GITHUB_SHA": self.sha})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        os.chdir(self.previous)
        self.temp.cleanup()

    def run_git(self, *args, cwd=None):
        return subprocess.run(
            ["git", *args], cwd=cwd or self.repo, check=True,
            capture_output=True, text=True,
        ).stdout

    def remote_file(self, name):
        self.run_git("fetch", "origin")
        return self.run_git("show", f"origin/main:{name}")

    def test_reserve_uncertain_complete_and_retry(self):
        # Verifica il ciclo completo: reserve duplicata, stato incerto, complete e skip finale.
        url = "https://example.invalid/post/"
        self.assertTrue(state.update("reserve", "bluesky", url))
        with self.assertRaisesRegex(RuntimeError, "Esito incerto"):
            state.update("reserve", "bluesky", url)
        self.assertTrue(state.update("complete", "bluesky", url))
        self.assertFalse(state.update("reserve", "bluesky", url))
        self.assertEqual(self.remote_file(".bluesky-sent.txt").splitlines(), [url])
        self.assertEqual(json.loads(self.remote_file(state.PENDING)), [])

    def test_platforms_preserve_each_others_state(self):
        # Una prenotazione Mastodon non deve cancellare o confondere una prenotazione Bluesky.
        url = "https://example.invalid/post/"
        state.update("reserve", "mastodon", url)
        state.update("reserve", "bluesky", url)
        state.update("complete", "mastodon", url)
        self.assertEqual(json.loads(self.remote_file(state.PENDING)),
                         [{"platform": "bluesky", "url": url}])
        self.assertEqual(self.remote_file(".mastodon-sent.txt").splitlines(), [url])

    def test_changed_source_blocks_reservation_but_not_completion(self):
        # Complete resta consentito dopo un cambiamento di sorgente, perché deve riconciliare
        # un invio già avvenuto; una nuova prenotazione invece deve essere bloccata.
        url = "https://example.invalid/post/"
        state.update("reserve", "mastodon", url)
        self.run_git("fetch", "origin")
        self.run_git("merge", "--ff-only", "origin/main")
        (self.repo / "source.txt").write_text("v2", encoding="utf-8")
        self.run_git("add", "source.txt")
        self.run_git("commit", "-m", "update source")
        self.run_git("push", "origin", "main")
        with self.assertRaisesRegex(RuntimeError, "sorgente"):
            state.update("reserve", "bluesky", url)
        self.assertTrue(state.update("complete", "mastodon", url))

    def test_retries_after_concurrent_log_push(self):
        # Simula un altro push mentre il test sta aggiornando main: il codice deve rilevare
        # il rifiuto, rifare fetch e applicare il proprio cambio sopra il nuovo stato remoto.
        other = self.root / "other"
        self.run_git("clone", "--branch", "main", str(self.remote), str(other))
        self.run_git("config", "user.name", "Other", cwd=other)
        self.run_git("config", "user.email", "other@example.invalid", cwd=other)
        original_git = state.git
        raced = False

        def concurrent_git(*args, **kwargs):
            nonlocal raced
            if args[0] == "push" and not raced:
                raced = True
                (other / ".mastodon-sent.txt").write_text("https://example.invalid/other/\n",
                                                        encoding="utf-8")
                self.run_git("add", ".mastodon-sent.txt", cwd=other)
                self.run_git("commit", "-m", "other publication", cwd=other)
                self.run_git("push", "origin", "main", cwd=other)
            return original_git(*args, **kwargs)

        with patch.object(state, "git", side_effect=concurrent_git):
            self.assertTrue(state.update("reserve", "bluesky", "https://example.invalid/post/"))
        self.assertTrue(raced)
        self.assertEqual(self.remote_file(".mastodon-sent.txt").strip(),
                         "https://example.invalid/other/")
        self.assertEqual(len(json.loads(self.remote_file(state.PENDING))), 1)


class PrepareBlueskyTest(unittest.TestCase):
    def setUp(self):
        # Crea un sito minimo con feed, pagina HTML, copertina e un log sent vuoto.
        self.temp = tempfile.TemporaryDirectory()
        self.previous = Path.cwd()
        os.chdir(self.temp.name)
        Path("public/p/example").mkdir(parents=True)
        Path("public/p/example/index.html").write_text(
            '<meta property="og:image" content="https://example.invalid/blog/cover.jpg">'
            '<meta name="description" content="Descrizione">'
            '<a class="p-category">Musica</a>', encoding="utf-8"
        )
        Path("public/cover.jpg").write_bytes(b"cover")
        Path("public/index.xml").write_text(
            "<rss><channel><item><title>Titolo</title>"
            "<link>https://example.invalid/blog/p/example/</link>"
            "</item></channel></rss>", encoding="utf-8"
        )
        Path("sent.txt").write_text("", encoding="utf-8")

    def tearDown(self):
        os.chdir(self.previous)
        self.temp.cleanup()

    def test_prepares_matrix_and_skips_sent_url(self):
        # Conferma JSON, file cover e comportamento a due passaggi: non-sent poi sent.
        url = "https://example.invalid/blog/p/example/"
        self.assertEqual(prepare_bluesky.prepare("sent.txt"), [{
            "url": url, "title": "Titolo",
            "text": f"Titolo:\nDescrizione\n{url}",
            "tags": "Musica", "image": "cover-0.jpg",
        }])
        self.assertEqual(Path("bluesky-covers/cover-0.jpg").read_bytes(), b"cover")
        Path("sent.txt").write_text(url + "\n", encoding="utf-8")
        self.assertEqual(prepare_bluesky.prepare("sent.txt"), [])

    def test_excludes_posts_with_syndicate_false(self):
        Path("public/p/private").mkdir(parents=True)
        Path("public/p/private/index.html").write_text(
            '<meta name="syndicate" content="false">'
            '<meta property="og:image" content="https://example.invalid/blog/cover.jpg">'
            '<meta name="description" content="Descrizione">'
            '<a class="p-category">Musica</a>', encoding="utf-8"
        )
        Path("public/index.xml").write_text(
            "<rss><channel>"
            "<item><title>Privato</title>"
            "<link>https://example.invalid/blog/p/private/</link></item>"
            "<item><title>Pubblico</title>"
            "<link>https://example.invalid/blog/p/example/</link></item>"
            "</channel></rss>", encoding="utf-8"
        )

        posts = prepare_bluesky.prepare("sent.txt")

        self.assertEqual([post["title"] for post in posts], ["Pubblico"])

    def test_rejects_path_outside_public(self):
        # Protegge da URL o metadati che tentano di uscire dalla cartella public/.
        with self.assertRaisesRegex(RuntimeError, "fuori dalla directory"):
            prepare_bluesky.local_file("https://example.invalid/blog/../secret")


class PublishMastodonTest(unittest.TestCase):
    """Test del ramo Mastodon; il nome Bridgy resta solo nel secret e nell'endpoint."""
    def setUp(self):
        # Mock minimo: feed reale in formato XML e HTML del post, senza rete esterna.
        self.temp = tempfile.TemporaryDirectory()
        self.previous = Path.cwd()
        os.chdir(self.temp.name)
        Path("public").mkdir()
        Path("public/index.xml").write_text(
            "<rss><channel><item><link>https://example.invalid/post/</link>"
            "</item></channel></rss>", encoding="utf-8"
        )

    def tearDown(self):
        os.chdir(self.previous)
        self.temp.cleanup()

    def test_completion_only_follows_successful_post(self):
        # Dopo HTTP positivo chiamare reserve e complete; nessun invio deve lasciare la prenotazione.
        page = (b'<meta property="og:title" content="Title">'
                b'<meta name="description" content="Description">'
                b'<meta property="og:image" content="https://example.invalid/image.jpg">')
        url = "https://example.invalid/post/"
        response = unittest.mock.MagicMock()
        response.__enter__.return_value.status = 201
        with (patch.dict(os.environ, {"BRIDGY_TOKEN": "test-token"}),
              patch.object(publish_mastodon.subprocess, "run",
                           return_value=SimpleNamespace(stdout="")),
              patch.object(publish_mastodon.time, "sleep"),
              patch.object(publish_mastodon, "fetch", side_effect=[page, b"image"]),
              patch.object(publish_mastodon, "update", return_value=True) as update,
              patch.object(publish_mastodon, "urlopen", return_value=response) as urlopen):
            publish_mastodon.main()
        self.assertEqual(update.call_args_list,
                         [call("reserve", "mastodon", url),
                          call("complete", "mastodon", url)])
        request = urlopen.call_args.args[0]
        body = request.data.decode("utf-8")
        self.assertIn("content=Title%3A%0ADescription", body)
        self.assertIn("Description", body)
        self.assertIn(url.replace(":", "%3A").replace("/", "%2F"), body)
        self.assertIn("photo=https%3A%2F%2Fexample.invalid%2Fimage.jpg", body)

    def test_failed_post_leaves_reservation_uncompleted(self):
        # Timeout mockato deve fermare lo script dopo reserve: il test esclude complete,
        # lasciando al recovery manuale il compito di riconciliare l'esito incerto.
        page = (b'<meta property="og:title" content="Title">'
                b'<meta name="description" content="Description">'
                b'<meta property="og:image" content="https://example.invalid/image.jpg">')
        with (patch.dict(os.environ, {"BRIDGY_TOKEN": "test-token"}),
              patch.object(publish_mastodon.subprocess, "run",
                           return_value=SimpleNamespace(stdout="")),
              patch.object(publish_mastodon.time, "sleep"),
              patch.object(publish_mastodon, "fetch", side_effect=[page, b"image"]),
              patch.object(publish_mastodon, "update", return_value=True) as update,
              patch.object(publish_mastodon, "urlopen", side_effect=TimeoutError),
              self.assertRaises(TimeoutError)):
            publish_mastodon.main()
        update.assert_called_once_with("reserve", "mastodon", "https://example.invalid/post/")

    def test_skips_posts_with_syndicate_false(self):
        page = b'<meta name="syndicate" content="false">'
        with (patch.dict(os.environ, {"BRIDGY_TOKEN": "test-token"}),
              patch.object(publish_mastodon.subprocess, "run",
                           return_value=SimpleNamespace(stdout="")),
              patch.object(publish_mastodon.time, "sleep"),
              patch.object(publish_mastodon, "fetch", return_value=page) as fetch,
              patch.object(publish_mastodon, "update") as update):
            publish_mastodon.main()

        fetch.assert_called_once_with("https://example.invalid/post/")
        update.assert_not_called()


if __name__ == "__main__":
    unittest.main()
