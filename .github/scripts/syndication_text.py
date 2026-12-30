import re

import regex


LIMITS = {"mastodon": 500, "bluesky": 300}
URL_RE = re.compile(
    r"(?<![\w@])(?:https?://)?(?:[a-z0-9][a-z0-9-]*\.)+[a-z]{2,}"
    r"(?::\d{2,6})?(?:/[\w/.\-_~.;:%?!@$#&()=+]*)?",
    re.IGNORECASE,
)
BLOG_URL_RE = re.compile(
    r"https?://www\.raffaelebianco\.it/blog/[a-z0-9_~./%\-]+", re.IGNORECASE
)


def mastodon_length(text, url):
    # Bridgy usa i pesi di brevity, più restrittivi dei grafemi di Mastodon.
    def weighted_length(value):
        return sum(
            1 if ord(char) <= 4351 or 8192 <= ord(char) <= 8205
            or 8208 <= ord(char) <= 8223 or 8242 <= ord(char) <= 8247 else 2
            for char in value
        )

    # Il permalink del blog ha una forma riconosciuta da Bridgy e costa 23.
    prefix, separator, suffix = text.rpartition(url)
    if separator and not suffix and BLOG_URL_RE.fullmatch(url):
        length = weighted_length(prefix) + 23
        text = prefix
    else:
        length = weighted_length(text)
    length += 23 * sum(1 for _ in URL_RE.finditer(text))
    return length


def format_post(title, description, url, platform):
    limit = LIMITS[platform]
    title = " ".join(title.splitlines()).strip()
    description = " ".join(description.splitlines()).strip()
    base = f"{title}:\n{url}"
    full = f"{title}:\n{description}\n{url}"

    def fits(text, strict):
        length = (mastodon_length(text, url) if platform == "mastodon"
                  else len(regex.findall(r"\X", text)))
        return (length < limit if strict else length <= limit) and (
            platform != "bluesky" or len(text.encode("utf-8")) <= 3000
        )

    if not fits(base, strict=False):
        raise RuntimeError(f"Titolo e permalink superano il limite {platform} per {url}")
    return full if description and fits(full, strict=True) else base
