import json
import os
from pathlib import Path
import shutil
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse
import xml.etree.ElementTree as ET


class PostMetadata(HTMLParser):
    """Parser minimo delle pagine generate: serve solo copertina Open Graph e categorie."""
    def __init__(self):
        super().__init__()
        self.image = ""
        self.categories = []
        self.description = ""
        self.syndicate = True
        self.reading_category = False
        self.category = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        # Copertina locale pubblicata da Hugo.
        if tag.lower() == "meta" and attrs.get("name", "").lower() == "syndicate":
            self.syndicate = attrs.get("content", "").strip().lower() != "false"
        elif tag.lower() == "meta" and attrs.get("property", "").lower() == "og:image":
            self.image = attrs.get("content", "").strip()
        elif tag.lower() == "meta" and (
            attrs.get("name", "").lower() == "description"
            or attrs.get("property", "").lower() == "og:description"
        ):
            self.description = attrs.get("content", "").strip()
        # Hugo marca le categorie con la classe Microformats p-category.
        elif tag.lower() == "a" and "p-category" in attrs.get("class", "").split():
            self.reading_category = True
            self.category = []

    def handle_data(self, data):
        if self.reading_category:
            self.category.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self.reading_category:
            category = "".join(self.category).strip()
            if category:
                self.categories.append(category)
            self.reading_category = False


def local_file(url, page=False):
    """Converte un URL pubblico in un file sotto public/, impedendo percorsi fuori dalla directory."""
    path = unquote(urlparse(url).path)
    if not path.startswith("/blog/"):
        raise RuntimeError(f"URL fuori dal percorso del sito: {url}")
    root = Path("public").resolve()
    result = (root / path[len("/blog/"):].lstrip("/")).resolve()
    if not result.is_relative_to(root):
        raise RuntimeError(f"URL fuori dalla directory public: {url}")
    if page:
        result = result / "index.html"
    if not result.is_file():
        raise RuntimeError(f"File generato da Hugo non trovato: {result}")
    return result


def prepare(sent_file):
    """Costruisce sia i dati JSON della matrice sia i file di copertina da trasferire."""
    sent = set(Path(sent_file).read_text(encoding="utf-8").splitlines())
    # Il feed è ordinato dal più recente: reversed produce l'ordine precedente/cronologico.
    items = reversed(ET.parse("public/index.xml").findall(".//item"))
    posts = []
    for item in items:
        url = (item.findtext("link") or "").strip()
        title = (item.findtext("title") or "").strip()
        if not url or url in sent:
            continue
        metadata = PostMetadata()
        metadata.feed(local_file(url, page=True).read_text(encoding="utf-8"))
        if not metadata.syndicate:
            continue
        if not metadata.image or not metadata.description or not metadata.categories:
            raise RuntimeError(f"Copertina, descrizione o categorie non trovate per {url}")
        image = local_file(metadata.image)
        if image.suffix.lower() not in {".jpg", ".jpeg", ".png", ".gif", ".webp"}:
            raise RuntimeError(f"Formato copertina non supportato: {image.suffix}")
        # Un nome indice permette di ritrovare la copertina scaricata nella matrice.
        cover = f"cover-{len(posts)}{image.suffix.lower()}"
        Path("bluesky-covers").mkdir(exist_ok=True)
        shutil.copyfile(image, Path("bluesky-covers") / cover)
        posts.append({"url": url, "title": title,
                      "text": f"{title}:\n{metadata.description}\n{url}",
                      "tags": ",".join(metadata.categories), "image": cover})
    # Limite espresso da GitHub Actions per una singola matrice.
    if len(posts) > 256:
        raise RuntimeError("La matrice supera il limite GitHub di 256 job.")
    return posts


if __name__ == "__main__":
    posts = prepare(sys.argv[1])
    # GITHUB_OUTPUT è l'unico canale fra job per passare JSON senza disco persistente.
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"posts={json.dumps(posts, ensure_ascii=False)}\n")
    print(f"Post nuovi da pubblicare su Bluesky: {len(posts)}")
