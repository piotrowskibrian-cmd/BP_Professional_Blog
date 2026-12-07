#!/usr/bin/env python3
"""Pull the podcast's Riverside RSS feed into the site before each build.

Writes _data/podcast.json (show info + episode list) and one page per
episode in _episodes/. Both are generated, so they're not committed.
Run by .github/workflows/deploy.yml on every build and once a day.

  python3 scripts/fetch_podcast.py                 # use feed from _config.yml
  python3 scripts/fetch_podcast.py --file feed.rss # offline test
"""
import argparse
import html
import json
import os
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IT = "{http://www.itunes.com/dtds/podcast-1.0.dtd}"
CONTENT = "{http://purl.org/rss/1.0/modules/content/}"


def feed_url():
    with open(os.path.join(ROOT, "_config.yml"), encoding="utf-8") as f:
        m = re.search(r'^\s+feed:\s*"([^"]+)"', f.read(), re.M)
    if not m:
        sys.exit("podcast.feed not found in _config.yml")
    return m.group(1)


def fetch(url):
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "brianpiotrowski.com site build"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(5 * (attempt + 1))
    sys.exit(f"could not fetch podcast feed: {last}")


def text(el, tag):
    x = el.find(tag)
    return (x.text or "").strip() if x is not None and x.text else ""


def fix_href(m):
    """Show notes sometimes link 'www.site.com' or 'name@site.com' with no scheme,
    which browsers (and Google) treat as a page on this site. Make them absolute."""
    q, url = m.group(1), m.group(2).strip()
    if not re.match(r"(?i)^(https?:|mailto:|tel:|/|#)", url):
        if "@" in url and "/" not in url:
            url = "mailto:" + url
        else:
            url = "https://" + url
    return f"href={q}{url}{q}"


def clean_html(s):
    s = re.sub(r"<p>\s*(<br\s*/?>)?\s*</p>", "", s or "")
    s = re.sub(r"<(script|style|iframe)[^>]*>.*?</\1>", "", s, flags=re.S | re.I)
    s = re.sub(r"""href=(["'])(.*?)\1""", fix_href, s)
    return s.strip()


def plain(s, limit=None):
    t = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    t = re.sub(r"\s+", " ", t).strip()
    if limit and len(t) > limit:
        t = t[:limit].rsplit(" ", 1)[0].rstrip(",.;:") + "…"
    return t


def duration(raw):
    raw = (raw or "").strip()
    if not raw:
        return ""
    if raw.isdigit():
        s = int(raw)
    else:
        parts = [int(p) for p in raw.split(":") if p.isdigit()]
        s = 0
        for p in parts:
            s = s * 60 + p
    h, m = divmod(s // 60, 60)
    return f"{h} hr {m} min" if h else f"{m} min"


def slugify(s):
    s = html.unescape(s).lower()
    s = re.sub(r"[’'`]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:80].rstrip("-")


# Old-site addresses Google still has that can't be derived from today's titles,
# keyed by episode number (from Search Console's Not found report).
OLD_BY_NUMBER = {
    "3": ["from-design-tables-to-lng-pipelines-brian-hannigans-journey-candidate-spotlight"],
    "4": ["from-college-projects-to-corporate-engineering-apollo-jones-candidate-spotlight"],
    "6": ["5-from-tinkering-to-engineering-jose-perezs-journey-candidate-spotlight-6"],
    "7": ["from-newsroom-to-nuclear-the-power-of-storytelling-with-dorothy-schneider-candid"],
    "8": ["inside-the-work-of-a-stress-engineer-navigating-challenges-of-flight-candidate-s"],
}


def old_slugs(title):
    """Addresses the old site used for an episode: the full title as a slug,
    with and without the trailing episode number."""
    t = html.unescape(title)
    out = []
    for variant in (re.sub(r"\s*#\s*\d+\s*$", "", t), t):
        s = re.sub(r"[\u2019'`]", "", variant.lower())
        s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
        for v in (s, s[:80].rstrip("-")):  # the old site cut addresses at 80 characters
            if v and v not in out:
                out.append(v)
    return out


SUFFIX = re.compile(r"[\s.\-\u2013\u2014|]*Candidate Spotlight(?:\s+Episode)?\s*#\s*\d+\s*$", re.I)
NAME = r"[A-Z][\w.\-]+(?: [A-Z][\w.\-]+){1,2}"


def parse_title(title, episode_type="", feed_number=""):
    """Work out episode number, trailer flag, clean topic and guest from a title.

    Handles both title styles used on the show:
      "Topic | Guest | CS #24"
      "Topic: Guest's Journey - Candidate Spotlight #6" (older episodes)
    Brian's own numbering in the title wins over the feed's episode number,
    which doesn't match his. The intro/trailer gets no number.
    """
    t = title.strip()
    trailer = episode_type.strip().lower() == "trailer" or bool(re.match(r"(?i)intro\b", t))
    nums = re.findall(r"#\s*(\d+)", t)
    num = "" if trailer else (nums[-1] if nums else feed_number.strip())
    if "|" in t:
        parts = [p.strip() for p in t.split("|")]
        topic = parts[0]
        guest = parts[1] if len(parts) > 2 else ""
        return num, trailer, topic, guest
    topic = SUFFIX.sub("", t).strip(" -\u2013")
    guest = ""
    for pat in (r"\bwith (" + NAME + r")\b",
                r"(" + NAME + r")[\u2019']s Journey",
                r":\s*(" + NAME + r")$"):
        m = re.search(pat, topic)
        if m:
            guest = m.group(1)
            break
    return num, trailer, topic, guest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file")
    args = ap.parse_args()
    data = open(args.file, "rb").read() if args.file else fetch(feed_url())
    ch = ET.fromstring(data).find("channel")
    img = ch.find(IT + "image")
    show = {
        "title": text(ch, "title"),
        "description": plain(text(ch, "description") or text(ch, IT + "summary")),
        "image": img.get("href") if img is not None else "",
        "episodes": [],
    }
    out_dir = os.path.join(ROOT, "_episodes")
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(".md"):
            os.remove(os.path.join(out_dir, f))
    # Redirects from the old site's episode addresses (full-title slugs,
    # e.g. /podcast/from-design-tables-to-lng-pipelines-brian-hannigans-journey-candidate-spotlight)
    redir_dir = os.path.join(ROOT, "_episode_redirects")
    os.makedirs(redir_dir, exist_ok=True)
    for f in os.listdir(redir_dir):
        if f.endswith(".html"):
            os.remove(os.path.join(redir_dir, f))
    used = set()
    for it in ch.findall("item"):
        title = text(it, "title")
        enc = it.find("enclosure")
        audio = enc.get("url") if enc is not None else ""
        if not title or not audio:
            continue
        try:
            dt = parsedate_to_datetime(text(it, "pubDate"))
        except Exception:  # noqa: BLE001
            continue
        desc = clean_html(text(it, CONTENT + "encoded") or text(it, "description"))
        eimg = it.find(IT + "image")
        num, trailer, topic, guest = parse_title(title, text(it, IT + "episodeType"),
                                                 text(it, IT + "episode"))
        slug = slugify(f"{num + '-' if num else ''}{guest or topic}") or "episode"
        while slug in used:
            slug += "-2"
        used.add(slug)
        ep = {
            "title": title,
            "topic": topic,
            "guest": guest,
            "number": num,
            "trailer": trailer,
            "date": dt.strftime("%Y-%m-%d"),
            "audio": audio,
            "duration": duration(text(it, IT + "duration")),
            "image": eimg.get("href") if eimg is not None else show["image"],
            "summary": plain(desc, 220),
            "slug": slug,
            "url": f"/podcast/{slug}/",
        }
        show["episodes"].append(ep)
        olds = old_slugs(title) + OLD_BY_NUMBER.get(str(num), [])
        if num and slug.startswith(f"{num}-"):
            olds.append(slug[len(num) + 1:])  # same address without the episode number
        for old in olds:
            if old != slug and old not in used:
                used.add(old)
                with open(os.path.join(redir_dir, old + ".html"), "w", encoding="utf-8") as f:
                    f.write(f"---\nlayout: redirect\npermalink: /podcast/{old}/\n"
                            f"redirect_to: {ep['url']}\nsitemap: false\n---\n")
        front = {k: ep[k] for k in ("title", "topic", "guest", "number", "trailer", "date",
                                    "audio", "duration", "image", "summary")}
        front["description"] = ep["summary"]
        with open(os.path.join(out_dir, slug + ".md"), "w", encoding="utf-8") as f:
            f.write("---\n")
            for k, v in front.items():
                f.write(f"{k}: {json.dumps(v, ensure_ascii=False)}\n")
            f.write("---\n\n" + desc + "\n")
    show["episodes"].sort(key=lambda e: e["date"], reverse=True)
    show["interviews"] = sum(1 for e in show["episodes"] if not e["trailer"])
    os.makedirs(os.path.join(ROOT, "_data"), exist_ok=True)
    with open(os.path.join(ROOT, "_data", "podcast.json"), "w", encoding="utf-8") as f:
        json.dump(show, f, ensure_ascii=False, indent=1)
    print(f"{len(show['episodes'])} episodes")


if __name__ == "__main__":
    main()
