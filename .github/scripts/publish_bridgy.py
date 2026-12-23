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
    """Legge i metadati HTML necessari alla richiesta Micropub di Bridgy."""
    def __init__(self):
        super().__init__()
        self.title = ""
        self.description = ""
        self.image = ""

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "meta":
            return
        attrs = dict(attrs)
        if attrs.get("property", "").lower() == "og:title":
            self.title = attrs.get("content", "").strip()
        elif attrs.get("name", "").lower() == "description":
            self.description = attrs.get("content", "").strip()
        elif attrs.get("property", "").lower() == "og:image":
            self.image = attrs.get("content", "").strip()


def fetch(url):
    """Richiede una risorsa pubblica con timeout: un errore resta recuperabile al retry."""
    with urlopen(url, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"Risposta HTTP {response.status} per {url}")
        return response.read()


def main():
    # Il feed locale evita richieste di verifica alla rete prima dell'invio.
    feed = ET.parse(Path("public/index.xml"))
    # Il log remoto è la sorgente di verità, non quello presente nel checkout temporaneo.
    sent = set(subprocess.run(
        ["git", "show", "origin/main:.bridgy-sent.txt"],
        text=True, capture_output=True, check=True,
    ).stdout.splitlines())
    urls = [(item.text or "").strip() for item in reversed(feed.findall(".//item/link"))]
    urls = [url for url in urls if url and url not in sent]
    if not urls:
        print("Nessun nuovo post da inviare a Bridgy.")
        return
    # Bridgy usa Micropub con bearer token; manca il secret significa stop con errore esplicito.
    token = os.environ.get("BRIDGY_TOKEN", "")
    if not token:
        raise RuntimeError("Secret BRIDGY_MICROPUB_TOKEN non configurato.")
    time.sleep(10)
    for url in urls:
        metadata = PageMetadata()
        metadata.feed(fetch(url).decode("utf-8"))
        if not metadata.title or not metadata.description or not metadata.image:
            raise RuntimeError(f"Titolo, descrizione o copertina mancanti per {url}")
        # Verifica che la copertina sia raggiungibile prima di creare la prenotazione.
        fetch(metadata.image)
        # Il reserve può saltare l'URL se un tentativo precedente lo ha già registrato.
        if not update("reserve", "bridgy", url):
            print(f"Post già registrato: {url}")
            continue
        data = urlencode({
            "d": "h-entry",
            "content": f"{metadata.description}:\n{url}",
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
                raise RuntimeError(f"Bridgy ha risposto con HTTP {response.status} per {url}")
        # Complete viene chiamato solo dopo una risposta HTTP positiva:
        # timeout o eccezione lasciano volutamente una prenotazione per il recupero manuale.
        update("complete", "bridgy", url)
        print(f"Post pubblicato: {url}")
        time.sleep(3)


if __name__ == "__main__":
    main()
