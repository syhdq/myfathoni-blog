#!/usr/bin/env python3
"""Sekali jalan: tarik semua tulisan dari API publik WordPress.com
-> src/content/posts/*.md + gambar lokal di public/images/posts/.

Jalankan dari root repo:  python3 scripts/fetch_wordpress.py
Aman dijalankan ulang: gambar yang sudah ada tidak diunduh lagi.
"""
import html
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

SITE = "myfathony.wordpress.com"
API = f"https://public-api.wordpress.com/wp/v2/sites/{SITE}"
ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "src/content/posts"
IMAGES_DIR = ROOT / "public/images/posts"
CATEGORY_FIX = {"Tak Berkategori": "Opini", "Uncategorized": "Opini"}
ARABIC = re.compile(r"[؀-ۿ]")


def get(url, tries=6):
    """GET dengan retry + backoff (API kadang balas 429)."""
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "arsip-myfathony/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise
        except urllib.error.URLError:
            pass
        time.sleep(2 * 2**i)
    raise SystemExit(f"Gagal mengambil {url}")


def download(url):
    """Simpan file asli (tanpa ?w= resize) ke public/images/posts, kembalikan path lokal."""
    url = url.split("?")[0]
    name = url.rsplit("/", 1)[1]
    dest = IMAGES_DIR / name
    if not dest.exists():
        dest.write_bytes(get(url))
        time.sleep(1)
    return f"/images/posts/{name}"


def attr(tag, name):
    m = re.search(rf'\s{name}="([^"]*)"', tag)
    return html.unescape(m.group(1)) if m else ""


def rebuild_img(m):
    tag = m.group(0)
    src = download(attr(tag, "data-orig-file") or attr(tag, "src"))
    alt = html.escape(attr(tag, "alt"))
    size = attr(tag, "data-orig-size").split(",")
    dims = f' width="{size[0]}" height="{size[1]}"' if len(size) == 2 else ""
    return f'<img src="{src}" alt="{alt}"{dims} loading="lazy">'


def mark_rtl(m):
    tag, inner = m.group(1), m.group(2)
    text = re.sub(r"<[^>]+>|\s", "", inner)
    if text and len(ARABIC.findall(text)) / len(text) > 0.5:
        return f'<{tag} dir="rtl" lang="ar">{inner}</{tag}>'
    return m.group(0)


def caption_to_paragraphs(m):
    """Di "Bergeraklah!" seluruh isi tulisan tak sengaja masuk ke caption gambar."""
    img, cap = m.group(1), m.group(2)
    if len(plain(cap)) < 300:
        return m.group(0)
    paras = [re.sub(r"^(?:<br\s*/?>\s*)+", "", c).strip() for c in re.split(r"(?:<br\s*/?>\s*){2,}", cap)]
    return f"<figure>{img}</figure>\n" + "\n".join(f"<p>{p}</p>" for p in paras if p)


def clean(body):
    body = re.sub(r"<img\b[^>]*>", rebuild_img, body)
    body = re.sub(r'\s(?:class|style|id|data-[\w-]+)="[^"]*"', "", body)
    body = re.sub(r"</?(?:span|div)\b[^>]*>", "", body)
    body = re.sub(r"<figure>\s*(<img[^>]*>)\s*<figcaption>(.*?)</figcaption>\s*</figure>", caption_to_paragraphs, body, flags=re.S)
    body = body.replace("&nbsp;", " ").replace("\xa0", " ")
    body = re.sub(r"[ \t]{2,}", " ", body)
    body = re.sub(r"<p>\s+", "<p>", body)
    body = re.sub(r"\s+</p>", "</p>", body)
    body = re.sub(r"<p>(?:\s|<br\s*/?>)*</p>", "", body)
    body = re.sub(r"<(p|h3)>(.*?)</\1>", mark_rtl, body, flags=re.S)
    # Isi tidak punya h2; h3 langsung di bawah judul (h1) melompati satu tingkat.
    body = re.sub(r"<(/?)h3\b", r"<\1h2", body)
    # Baris berindentasi 4 spasi akan dibaca Markdown sebagai blok kode.
    body = "\n".join(line.strip() for line in body.splitlines())
    return re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"


def plain(s):
    # Tag inline dibuang tanpa spasi ("<strong>P</strong>ribadi" -> "Pribadi"); tag blok jadi spasi.
    s = re.sub(r"</?(?:em|strong|i|b|span|a|sup|sub)\b[^>]*>", "", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s)).replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


def excerpt(body, words=28):
    body = re.sub(r'<(p|h2)[^>]*dir="rtl"[^>]*>.*?</\1>', " ", body, flags=re.S)  # ayat Arab bukan cuplikan
    w = plain(body).split()
    return " ".join(w[:words]) + ("…" if len(w) > words else "")


def main():
    POSTS_DIR.mkdir(parents=True, exist_ok=True)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    cats = {c["id"]: html.unescape(c["name"]) for c in json.loads(get(f"{API}/categories?per_page=100"))}
    time.sleep(1)
    posts = json.loads(get(f"{API}/posts?per_page=100"))

    for p in posts:
        date = p["date"][:10]
        cat = cats.get(p["categories"][0], "Opini") if p["categories"] else "Opini"
        cat = CATEGORY_FIX.get(cat, cat)
        body = clean(p["content"]["rendered"])
        meta = {
            "title": plain(p["title"]["rendered"]),
            "slug": p["slug"],
            "category": cat,
            "excerpt": excerpt(body),
            "original_url": p["link"],
        }
        if p.get("jetpack_featured_media_url"):
            meta["cover"] = download(p["jetpack_featured_media_url"])
        fm = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in meta.items())
        out = POSTS_DIR / f"{date}-{p['slug']}.md"
        out.write_text(f"---\n{fm}\ndate: {p['date']}Z\n---\n\n{body}", encoding="utf-8")
        print("ok", out.name)

    # Cek mandiri: jumlah cocok, tidak ada hotlink, semua gambar ada.
    files = list(POSTS_DIR.glob("*.md"))
    assert len(files) == len(posts), (len(files), len(posts))
    for f in files:
        text = f.read_text(encoding="utf-8")
        assert "wordpress.com/wp-content" not in text.split("---", 2)[2], f"hotlink di {f.name}"
        for src in re.findall(r"/images/posts/[^\"\s]+", text):
            assert (ROOT / "public" / src.lstrip("/")).exists(), f"gambar hilang: {src}"
    print(f"Selesai: {len(posts)} tulisan, {len(list(IMAGES_DIR.iterdir()))} gambar.")


if __name__ == "__main__":
    main()
