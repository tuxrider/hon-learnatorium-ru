"""Шаг 1. Загружает мастер-файл игровых данных и списки slug'ов героев/предметов.

Результат:
  raw/gamedata.json      — heroes / items / abilities / strings / heroGuides / itemCategories
  raw/index_heroes.json  — [{name, slug, icon}]
  raw/index_items.json   — [{name, slug, icon}]
  raw/ssr_payload.json   — извлечённый из страницы JSON с актуальными хешами ассетов
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import BUILD, RAW, SITE_ROOT, UA, LANG  # noqa: E402

S = requests.Session()
S.headers.update({"User-Agent": UA, "Accept-Language": "ru,en;q=0.8"})


def get(url: str, **kw) -> requests.Response:
    r = S.get(url, timeout=45, **kw)
    r.raise_for_status()
    return r


def ssr_payload(html: str) -> dict:
    m = re.search(
        r'<script[^>]*type="application/json"[^>]*id="hon-ssr"[^>]*>(.*?)</script>',
        html,
        re.S,
    )
    if not m:
        m = re.search(
            r'<script[^>]*id="hon-ssr"[^>]*type="application/json"[^>]*>(.*?)</script>',
            html,
            re.S,
        )
    return json.loads(m.group(1)) if m else {}


def parse_grid(html: str) -> list[dict]:
    """Карточки на страницах /learnatorium/heroes и /learnatorium/items."""
    soup = BeautifulSoup(html, "html.parser")
    out, seen = [], set()
    for a in soup.select('a[href*="/learnatorium/"]'):
        href = a.get("href", "")
        m = re.search(r"/learnatorium/(heroes|items)/([^/?#]+)$", href)
        if not m:
            continue
        kind, slug = m.group(1), m.group(2)
        if slug in seen:
            continue
        img = a.find("img")
        name = (img.get("alt") if img else None) or a.get_text(" ", strip=True)
        if not name or len(slug) > 60:
            continue
        seen.add(slug)
        out.append(
            {"kind": kind, "slug": slug, "name": name.strip(),
             "icon": img.get("src") if img else None}
        )
    return out


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)

    # --- якобы-главная страница learnatorium: отдаёт SSR-payload с хешем gamedata
    first = get(f"{SITE_ROOT}/{LANG}/learnatorium/heroes").text
    payload = ssr_payload(first)
    (RAW / "ssr_payload.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    gd_path = payload.get("files", {}).get("gamedata")
    if not gd_path:
        # на индексной странице payload может быть пустым — берём из страницы героя
        one = ssr_payload(get(f"{SITE_ROOT}/{LANG}/learnatorium/heroes/accursed").text)
        gd_path = one.get("files", {}).get("gamedata")
    if not gd_path:
        raise SystemExit("не удалось найти assets/gamedata-*.json в SSR-payload")
    print("gamedata asset:", gd_path)
    gd = get(f"{SITE_ROOT}{gd_path}").json()
    (RAW / "gamedata.json").write_text(
        json.dumps(gd, ensure_ascii=False), encoding="utf-8"
    )
    for k in ("heroes", "items", "abilities", "strings", "heroGuides", "itemCategories"):
        print(f"  {k}: {len(gd.get(k, []))}")

    heroes = [x for x in parse_grid(first) if x["kind"] == "heroes"]
    items_html = get(f"{SITE_ROOT}/{LANG}/learnatorium/items").text
    items = [x for x in parse_grid(items_html) if x["kind"] == "items"]
    print("index heroes:", len(heroes), "index items:", len(items))
    (RAW / "index_heroes.json").write_text(
        json.dumps(heroes, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (RAW / "index_items.json").write_text(
        json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
