"""Шаг 4. Скачивает все иконки (герои, способности, предметы, роли, атрибуты) локально.

Результат: images/<категория>/<имя>.<ext> и build/image_map.json (url -> relpath)
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import BUILD, CDN, IMAGES, SITE_ROOT, UA  # noqa: E402

lock = threading.Lock()
local = threading.local()


def sess() -> requests.Session:
    if not hasattr(local, "s"):
        s = requests.Session()
        s.headers.update({"User-Agent": UA})
        local.s = s
    return local.s


def local_name(url: str) -> str | None:
    """gamestorage/.../heroes/480/icon.webp -> heroes/480.webp, /media/img/role/x.png -> ui/x.png"""
    u = url
    if "://" in u:
        p = urlsplit(u).path
    else:
        p = u
    m = re.search(r"/(heroes|abilities|items)/(\d+|[A-Za-z0-9_]+)/([^/]+)$", p)
    if m:
        return f"{m.group(1)}/{m.group(2)}{Path(m.group(3)).suffix or '.webp'}"
    m = re.search(r"/(role|attributes|icons)/([^/]+)$", p)
    if m:
        return f"ui/{m.group(2)}"
    if p.endswith((".png", ".webp", ".jpg", ".jpeg", ".gif")):
        return f"ui/{Path(p).name}"
    return None


def collect() -> set[str]:
    ent = json.loads((BUILD / "entities.json").read_text(encoding="utf-8"))
    urls: set[str] = set()

    def add(u):
        if not u:
            return
        if u.startswith("//"):
            u = "https:" + u
        elif u.startswith("/"):
            u = SITE_ROOT + u
        elif not u.startswith("http"):
            u = f"{CDN}/{u.lstrip('/')}"
        urls.add(u)

    for h in ent["heroes"]:
        add(h.get("icon"))
        add(h.get("portrait"))
        for r in h.get("role_ratings", []) + h.get("role_icons", []):
            add(r.get("icon"))
        for s in h.get("stat_cards", []):
            for r in s.get("rows", []):
                add(r.get("icon"))
        for a in h["abilities"]:
            add(a.get("icon"))
    for it in ent["items"]:
        add(it.get("icon"))
        for x in it.get("components", []) + it.get("upgrades", []):
            add(x.get("icon"))
    for a in ent["other_abilities"]:
        add(a.get("icon"))
    return urls


def download(url: str, rel: str, failures: list) -> None:
    dst = IMAGES / rel
    if dst.exists() and dst.stat().st_size > 0:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(3):
        try:
            r = sess().get(url, timeout=40)
            if r.status_code == 200 and r.content:
                dst.write_bytes(r.content)
                return
            if r.status_code in (403, 404):
                break
        except Exception:
            pass
    with lock:
        failures.append(url)


def main() -> None:
    urls = collect()
    imap: dict[str, str] = {}
    failures: list[str] = []
    jobs = []
    for u in sorted(urls):
        rel = local_name(u)
        if rel is None:
            rel = "misc/" + hashlib.md5(u.encode()).hexdigest()[:12] + ".bin"
        imap[u] = f"images/{rel}"
        jobs.append((u, rel))
    print("уникальных ссылок:", len(jobs))
    with ThreadPoolExecutor(max_workers=10) as ex:
        list(ex.map(lambda a: download(a[0], a[1], failures), jobs))
    (BUILD / "image_map.json").write_text(
        json.dumps(imap, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    ok = sum(1 for u, rel in jobs if (IMAGES / rel).exists())
    print(f"скачано {ok}/{len(jobs)}, ошибок {len(failures)}")
    if failures:
        (BUILD / "image_failures.txt").write_text("\n".join(sorted(set(failures))), encoding="utf-8")
        print("первые ошибки:", failures[:6])
    total = sum(f.stat().st_size for f in IMAGES.rglob("*") if f.is_file())
    print(f"объем: {total / 1e6:.1f} МБ")


if __name__ == "__main__":
    main()
