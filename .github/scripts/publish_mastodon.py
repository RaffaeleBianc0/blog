import os
from html.parser import HTMLParser
from pathlib import Path
import subprocess
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

from syndication_state import update


class PageMetadata(HTMLParser):
    """Legge titolo, descrizione e copertina della pagina da pubblicare su Mastodon."""
    def __init__(self):
        super().__init__()
        self.title = ""
        self.description = ""
        self.image = ""
        self.syndicate = True

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "meta":
            return
        attrs = dict(attrs)
        if attrs.get("name", "").lower() == "syndicate":
            self.syndicate = attrs.get("content", "").strip().lower() != "false"
        elif attrs.get("property", "").lower() == "og:title":
            self.title = attrs.get("content", "").strip()
        elif (
            attrs.get("name", "").lower() == "description"
            or attrs.get("property", "").lower() == "og:description"
        ):
            self.description = attrs.get("content", "").strip()
        elif attrs.get("property", "").lower() == "og:image":
            self.image = attrs.get("content", "").strip()


def fetch(url):
    """Scarica pagina o immagine con timeout; un risultato HTTP diverso da 200 fallisce."""
    with urlopen(url, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"Risposta HTTP {response.status} per {url}")
        return response.read()


def main():
    # Legge il feed dell'artifact Hugo: titolo, URL e descrizioni arrivano dal sito stesso.
    feed = ET.parse(Path("public/index.xml"))
    # Il nuovo log Mastodon è la sorgente primaria; il vecchio log Bridgy resta compatibilità.
    sent = set(subprocess.run(
        ["git", "show", "origin/main:.mastodon-sent.txt"],
        text=True, capture_output=True, check=False,
    ).stdout.splitlines())
    legacy = subprocess.run(
        ["git", "show", "origin/main:.bridgy-sent.txt"],
        text=True, capture_output=True, check=False,
    ).stdout
    sent.update(line for line in legacy.splitlines() if line)
    urls = [(item.text or "").strip() for item in reversed(feed.findall(".//item/link"))]
    urls = [url for url in urls if url and url not in sent]
    if not urls:
        print("Nessun nuovo post da inviare a Mastodon.")
        return
    token = os.environ.get("BRIDGY_TOKEN", "")
    if not token:
        raise RuntimeError("Secret BRIDGY_MICROPUB_TOKEN non configurato.")
    time.sleep(10)
    for url in urls:
        metadata = PageMetadata()
        metadata.feed(fetch(url).decode("utf-8"))
        if not metadata.syndicate:
            print(f"Post escluso dalla syndication: {url}")
            continue
        if not metadata.title or not metadata.description or not metadata.image:
            raise RuntimeError(f"Titolo, descrizione o copertina mancanti per {url}")
        fetch(metadata.image)
        # Reserve viene scritto su Git prima dell'invio, così un timeout resta riconciliabile
        # e il retry non ripete automaticamente il post.
        if not update("reserve", "mastodon", url):
            print(f"Post già registrato su Mastodon: {url}")
            continue

        # Formato richiesto: titolo con due punti, descrizione su riga nuova, URL originale.
        # La copertina viene allegata come photo: Mastodon la mostra nella timeline.
        status_content = f"{metadata.title}:\n{metadata.description}\n{url}"
        data = urlencode({
            "d": "h-entry",
            "content": status_content,
            "photo": metadata.image,
        }).encode()
        request = Request(
            "https://brid.gy/micropub", data=data,
            headers={"Authorization": f"Bearer {token}",
                     "Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )
        with urlopen(request, timeout=30) as response:
            if not 200 <= response.status < 300:
                raise RuntimeError(f"Mastodon/Bridgy ha risposto con HTTP {response.status} per {url}")
        # Complete solo dopo una risposta positiva: timeout o interruzione restano incerti.
        update("complete", "mastodon", url)
        print(f"Post pubblicato su Mastodon: {url}")
        time.sleep(3)


if __name__ == "__main__":
    main()
