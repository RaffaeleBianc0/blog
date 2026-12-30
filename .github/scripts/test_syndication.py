import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import call, patch
from urllib.parse import parse_qs
import xml.etree.ElementTree as ET

import publish_mastodon
from syndication_text import format_post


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
        # Crea un sito minimo con indice, pagina HTML, copertina e un log sent vuoto.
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
        Path("public/bluesky.json").write_text(json.dumps([{
            "title": "Titolo", "url": "https://example.invalid/blog/p/example/"
        }]), encoding="utf-8")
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

    def test_rejects_path_outside_public(self):
        # Protegge da URL o metadati che tentano di uscire dalla cartella public/.
        with self.assertRaisesRegex(RuntimeError, "fuori dalla directory"):
            prepare_bluesky.local_file("https://example.invalid/blog/../secret")

    def test_omits_description_when_bluesky_limit_is_reached(self):
        page = Path("public/p/example/index.html")
        page.write_text(
            '<meta property="og:image" content="https://example.invalid/blog/cover.jpg">'
            f'<meta name="description" content="{"x" * 300}">'
            '<a class="p-category">Musica</a>', encoding="utf-8"
        )
        self.assertEqual(prepare_bluesky.prepare("sent.txt")[0]["text"],
                         "Titolo:\nhttps://example.invalid/blog/p/example/")


class SyndicationTextTest(unittest.TestCase):
    def test_description_requires_total_below_limit(self):
        for platform, limit in (("mastodon", 500), ("bluesky", 300)):
            with self.subTest(platform=platform):
                url = "https://www.RaffaeleBianco.it/blog/p/example/"
                url_length = 23 if platform == "mastodon" else len(url)
                length = limit - len("Titolo:\n\n") - url_length
                description = "x" * (length - 1)
                self.assertEqual(format_post("Titolo", description, url, platform),
                                 f"Titolo:\n{description}\n{url}")
                self.assertEqual(format_post("Titolo", "x" * length, url, platform),
                                 f"Titolo:\n{url}")
                self.assertEqual(format_post("Titolo", "x" * (length + 1), url, platform),
                                 f"Titolo:\n{url}")

    def test_bluesky_counts_graphemes_and_utf8_bytes(self):
        url = "https://example.invalid/post/"
        description = "👨‍👩‍👧‍👦" * 100
        self.assertEqual(format_post("Titolo", description, url, "bluesky"),
                         f"Titolo:\n{description}\n{url}")
        description = "a" + "\u0301" * 1600
        self.assertEqual(format_post("Titolo", description, url, "bluesky"),
                         f"Titolo:\n{url}")

    def test_mastodon_accounts_for_bridgy_unicode_weights(self):
        url = "https://example.invalid/post/"
        self.assertEqual(format_post("Titolo", "😀" * 240, url, "mastodon"),
                         f"Titolo:\n{url}")

    def test_mastodon_counts_known_blog_permalink_as_23(self):
        url = "https://www.RaffaeleBianco.it/blog/p/" + "x" * 100 + "/"
        description = "x" * (499 - len("Titolo:\n\n") - 23)
        self.assertEqual(format_post("Titolo", description, url, "mastodon"),
                         f"Titolo:\n{description}\n{url}")
        self.assertEqual(format_post("Titolo", description + "x", url, "mastodon"),
                         f"Titolo:\n{url}")

    def test_title_and_permalink_must_fit_without_description(self):
        for platform, limit in (("mastodon", 500), ("bluesky", 300)):
            with self.subTest(platform=platform):
                url = "https://www.RaffaeleBianco.it/blog/p/example/"
                url_length = 23 if platform == "mastodon" else len(url)
                title = "x" * (limit - len(":\n") - url_length)
                self.assertEqual(format_post(title, "x", url, platform), f"{title}:\n{url}")
                with self.assertRaisesRegex(RuntimeError, "Titolo e permalink"):
                    format_post(title + "x", "x", url, platform)

    def test_title_and_description_are_single_lines(self):
        self.assertEqual(format_post("Due\nrighe", "Prima\r\nSeconda",
                                     "https://example.invalid/post/", "bluesky"),
                         "Due righe:\nPrima Seconda\nhttps://example.invalid/post/")


class PublishMastodonTest(unittest.TestCase):
    """Test del ramo Mastodon; il nome Bridgy resta solo nel secret e nell'endpoint."""
    def setUp(self):
        # Mock minimo: indice JSON e HTML del post, senza rete esterna.
        self.temp = tempfile.TemporaryDirectory()
        self.previous = Path.cwd()
        os.chdir(self.temp.name)
        Path("public").mkdir()
        Path("public/mastodon.json").write_text(json.dumps([
            {"url": "https://example.invalid/post/", "title": "Title"}
        ]), encoding="utf-8")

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
        body = parse_qs(request.data.decode("utf-8"))
        self.assertEqual(body["content"], [f"Title:\nDescription\n{url}"])
        self.assertEqual(body["photo"], ["https://example.invalid/image.jpg"])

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

    def test_oversized_description_is_omitted_from_mastodon_post(self):
        page = (b'<meta property="og:title" content="Title">'
                b'<meta name="description" content="' + b"x" * 500 + b'">'
                b'<meta property="og:image" content="https://example.invalid/image.jpg">')
        response = unittest.mock.MagicMock()
        response.__enter__.return_value.status = 201
        with (patch.dict(os.environ, {"BRIDGY_TOKEN": "test-token"}),
              patch.object(publish_mastodon.subprocess, "run",
                           return_value=SimpleNamespace(stdout="")),
              patch.object(publish_mastodon.time, "sleep"),
              patch.object(publish_mastodon, "fetch", side_effect=[page, b"image"]),
              patch.object(publish_mastodon, "update", return_value=True),
              patch.object(publish_mastodon, "urlopen", return_value=response) as urlopen):
            publish_mastodon.main()
        body = parse_qs(urlopen.call_args.args[0].data.decode("utf-8"))
        self.assertEqual(body["content"], ["Title:\nhttps://example.invalid/post/"])

    def test_oversized_title_fails_before_reserving_or_posting(self):
        page = (b'<meta property="og:title" content="' + b"x" * 500 + b'">'
                b'<meta name="description" content="Description">'
                b'<meta property="og:image" content="https://example.invalid/image.jpg">')
        with (patch.dict(os.environ, {"BRIDGY_TOKEN": "test-token"}),
              patch.object(publish_mastodon.subprocess, "run",
                           return_value=SimpleNamespace(stdout="")),
              patch.object(publish_mastodon.time, "sleep"),
              patch.object(publish_mastodon, "fetch", return_value=page) as fetch,
              patch.object(publish_mastodon, "update") as update,
              patch.object(publish_mastodon, "urlopen") as urlopen,
              self.assertRaisesRegex(RuntimeError, "Titolo e permalink")):
            publish_mastodon.main()
        fetch.assert_called_once_with("https://example.invalid/post/")
        update.assert_not_called()
        urlopen.assert_not_called()

    def test_empty_index_needs_no_credentials_or_network(self):
        Path("public/mastodon.json").write_text("[]", encoding="utf-8")
        with (patch.dict(os.environ, {"BRIDGY_TOKEN": ""}),
              patch.object(publish_mastodon.subprocess, "run",
                           return_value=SimpleNamespace(stdout="")),
              patch.object(publish_mastodon, "fetch") as fetch,
              patch.object(publish_mastodon, "update") as update):
            publish_mastodon.main()
        fetch.assert_not_called()
        update.assert_not_called()


class HugoOutputsTest(unittest.TestCase):
    def test_destinations_are_independent(self):
        hugo = os.environ.get("HUGO_BINARY") or shutil.which("hugo")
        if not hugo:
            self.skipTest("Hugo non disponibile")
        root = Path(__file__).resolve().parents[2]
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            content = temp / "content"
            for name, outputs, category in [
                ("default", None, "test"),
                ("html", "[HTML]", "private"),
                ("rss", "[html, rss]", "test"),
                ("mastodon", "[HTML, Mastodon]", "test"),
                ("bluesky", "[HTML, Bluesky]", "test"),
                ("both", "[HTML, Mastodon, Bluesky]", "test"),
            ]:
                post = content / "post" / name
                post.mkdir(parents=True)
                front = f"outputs: {outputs}\n" if outputs is not None else ""
                (post / "index.md").write_text(
                    f"---\ntitle: {name}\ndate: 2026-01-01\n"
                    f"categories: [{category}]\n{front}---\nTest\n",
                    encoding="utf-8",
                )
            site = temp / "site"
            subprocess.run(
                [hugo, "--source", str(root), "--contentDir", str(content),
                 "--destination", str(site), "--minify", "--quiet"],
                check=True, capture_output=True, text=True,
            )
            rss = ET.parse(site / "index.xml")
            self.assertEqual({item.findtext("title") for item in rss.findall(".//item")},
                             {"default", "rss"})
            for platform, expected in [
                ("mastodon", {"default", "mastodon", "both"}),
                ("bluesky", {"default", "bluesky", "both"}),
            ]:
                posts = json.loads((site / f"{platform}.json").read_text(encoding="utf-8"))
                self.assertEqual({post["title"] for post in posts}, expected)
            for feed in [site / "post" / "index.xml",
                         site / "categories" / "test" / "index.xml"]:
                items = ET.parse(feed).findall(".//item")
                self.assertEqual({item.findtext("title") for item in items}, {"default", "rss"})
            self.assertEqual(ET.parse(site / "categories" / "private" / "index.xml")
                             .findall(".//item"), [])
            for name in ("default", "html", "rss", "mastodon", "bluesky", "both"):
                self.assertTrue((site / "p" / name / "index.html").is_file(), name)
            single_feed = ET.parse(site / "p" / "rss" / "index.xml")
            self.assertEqual([item.findtext("title") for item in single_feed.findall(".//item")],
                             ["rss"])
            self.assertFalse((site / "p" / "mastodon" / "mastodon.json").exists())
            self.assertFalse((site / "p" / "bluesky" / "bluesky.json").exists())

            private_content = temp / "private-content" / "post" / "private"
            private_content.mkdir(parents=True)
            (private_content / "index.md").write_text(
                "---\ntitle: private\ndate: 2026-01-01\n"
                "categories: [private]\noutputs: [HTML]\n---\nTest\n",
                encoding="utf-8",
            )
            private_site = temp / "private-site"
            subprocess.run(
                [hugo, "--source", str(root), "--contentDir", str(temp / "private-content"),
                 "--destination", str(private_site), "--minify", "--quiet"],
                check=True, capture_output=True, text=True,
            )
            for platform in ("mastodon", "bluesky"):
                self.assertEqual(json.loads((private_site / f"{platform}.json")
                                            .read_text(encoding="utf-8")), [])


if __name__ == "__main__":
    unittest.main()
