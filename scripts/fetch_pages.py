"""Шаг 2. Парсит все страницы героев и предметов Learnatorium в структурированный JSON.

Источники текста — серверный HTML (числа уже раскрыты, ^ markup развёрнут).
Результат: raw/hero_pages.json, raw/item_pages.json
"""
from __future__ import annotations

import json
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from bs4.element import Tag

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import RAW, SITE_ROOT, UA, LANG  # noqa: E402

BASE = f"{SITE_ROOT}/{LANG}/learnatorium"
WORKERS = 6
RETRIES = 4

local = threading.local()
lock = threading.Lock()


def sess() -> requests.Session:
    if not hasattr(local, "s"):
        s = requests.Session()
        s.headers.update({"User-Agent": UA, "Accept-Language": "ru,en;q=0.8"})
        local.s = s
    return local.s


def fetch(url: str) -> str | None:
    for attempt in range(RETRIES):
        try:
            r = sess().get(url, timeout=40)
            if r.status_code == 404:
                return None
            r.raise_for_status()
            return r.text
        except Exception as e:  # сетевые рвы/таймауты
            with lock:
                print(f"  retry {attempt + 1} {url}: {e}")
            time.sleep(1.5 * (attempt + 1))
    return None


def text(node: Tag | None) -> str:
    """Текст с сохранением переносов строк (<br>, <p>)."""
    if node is None:
        return ""
    for br in node.find_all(["br"]):
        br.replace_with("\n")
    for p in node.find_all("p"):
        p.append("\n")
    s = node.get_text()
    s = re.sub(r"[ \t\r\f\v]+", " ", s)
    s = re.sub(r" ?\n ?", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def cls(el: Tag) -> str:
    c = el.get("class") or []
    return " ".join(c)


# ---------------------------------------------------------------- heroes
def parse_hero(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    root = soup.select_one(".hero-detail-view") or soup
    out: dict = {}

    out["name"] = text(root.select_one("h1.learnatorium-entity-title")) or text(soup.find("h1"))

    roles, tags = [], []
    for el in root.select(".hero-roles .hero-role-badge"):
        roles.append(
            {"role": text(el), "icon": (el.find("img") or {}).get("src")}
        )
    for el in root.select(".hero-roles .hero-category-tag"):
        tags.append(text(el))
    out["roles"], out["category_tags"] = roles, tags

    diff = root.select_one(".difficulty-card")
    if diff is not None:
        full = len(diff.select(".role-diamond:not(.empty)"))
        half = len(diff.select(".role-diamond.half:not(.empty)"))
        out["difficulty"] = full + (0.5 if half else 0)
        out["difficulty_max"] = len(diff.select(".role-diamond"))

    out["lore"] = text(root.select_one(".hero-subtitle"))

    stats = []
    for card in root.select(".hero-stats-section .stat-card"):
        rows = []
        for row in card.select("div.d-flex.align-items-center"):
            lab = row.select_one("p.stat-label")
            val = row.select_one("h6")
            if lab is None or val is None:
                continue
            img = row.find("img")
            rows.append(
                {
                    "label": text(lab),
                    "value": text(val),
                    "icon": img.get("src") if img else None,
                }
            )
        stats.append({"group": text(card.find("h5")), "rows": rows})
    out["stat_cards"] = stats

    ratings = []
    for card in root.select(".role-card"):
        img = card.find("img")
        scores = re.findall(r"(\d+)\s*/\s*(\d+)", text(card))
        ratings.append(
            {
                "role": text(card.find("h5")),
                "icon": img.get("src") if img else None,
                "score": int(scores[0][0]) if scores else None,
                "max": int(scores[0][1]) if scores else None,
            }
        )
    out["role_ratings"] = ratings

    abilities = []
    for card in root.select(".ability-card"):
        slot = card.select_one(".ability-slot-badge")
        img = card.select_one("img.ability-icon") or card.find("img")
        badges = [
            text(b)
            for b in card.select(".castable-badge, .ultimate-badge")
        ]
        abilities.append(
            {
                "slot": text(slot),
                "slot_is_ultimate": slot is not None and "ultimate" in cls(slot),
                "name": text(card.select_one(".ability-name")),
                "description": text(card.select_one(".ability-description")),
                "stats": [text(s) for s in card.select(".ability-stats .ability-stat")],
                "badges": badges,
                "icon": img.get("src") if img else None,
            }
        )
    out["abilities"] = abilities
    return out


# ---------------------------------------------------------------- items
def parse_wiki_grid(container: Tag) -> list[dict]:
    items = []
    for el in container.select(".wiki-item"):
        img = el.find("img")
        a = el.find("a")
        m = re.search(r"/learnatorium/items/([^/?#]+)", a.get("href", "")) if a else None
        items.append(
            {
                "name": text(el.select_one(".wiki-item-name")),
                "cost": text(el.select_one(".wiki-item-cost")),
                "slug": m.group(1) if m else None,
                "icon": img.get("src") if img else None,
                "is_recipe": "Recipe" in text(el.select_one(".wiki-item-name")),
            }
        )
    return items


def parse_item(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    root = soup.select_one(".item-detail-view") or soup
    out: dict = {}
    out["name"] = text(root.select_one("h1"))

    chips = [text(c) for c in root.select(".item-category-tag, .shop-category-tag, .badge")]
    out["chips"] = chips

    cost = root.select_one(".item-detail-cost")
    out["cost_text"] = text(cost)

    sections = []
    for sec in root.select(".tooltip-section"):
        heading = text(sec.select_one(".tooltip-heading"))
        lines = []
        for el in sec.find_all(["p", "div", "span"], recursive=False):
            if "tooltip-heading" in cls(el):
                continue
            t = text(el)
            if t:
                lines.append({"class": cls(el), "text": t})
        if not lines:  # плоский вариант вёрстки
            body = sec.select_one(".tooltip-text") or sec
            t = text(body)
            if t:
                lines.append({"class": "raw", "text": t})
        sections.append({"heading": heading, "lines": lines})
    out["tooltip_sections"] = sections

    comps = root.select_one(".item-components-section")
    out["components"] = parse_wiki_grid(comps) if comps else []
    out["components_heading"] = text(comps.find(["h4", "h5", "p"])) if comps else ""
    ups = root.select_one(".item-upgrade-section")
    out["upgrades"] = parse_wiki_grid(ups) if ups else []
    out["upgrades_heading"] = text(ups.find(["h4", "h5", "p"])) if ups else ""
    return out


# ---------------------------------------------------------------- driver
def job(kind: str, slug: str) -> tuple[str, dict | None]:
    html = fetch(f"{BASE}/{kind}/{slug}")
    if html is None:
        return slug, None
    parser = parse_hero if kind == "heroes" else parse_item
    try:
        data = parser(html)
    except Exception as e:
        return slug, {"__error__": f"{type(e).__name__}: {e}", "slug": slug}
    data["slug"] = slug
    data["url"] = f"{BASE}/{kind}/{slug}"
    return slug, data


def main() -> None:
    names = {"heroes": ("index_heroes.json", "hero_pages.json"),
             "items": ("index_items.json", "item_pages.json")}
    only = sys.argv[1] if len(sys.argv) > 1 else None
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
    todo = [k for k in ("heroes", "items") if only in (None, k)]
    for kind in todo:
        entries = json.loads((RAW / names[kind][0]).read_text(encoding="utf-8"))
        slugs = [e["slug"] for e in entries]
        print(f"{kind}: {len(slugs)} pages")
        results: dict[str, dict] = {}
        fails: list[str] = []
        with ThreadPoolExecutor(max_workers=WORKERS) as ex:
            for i, (slug, data) in enumerate(
                ex.map(lambda s: job(kind, s), slugs[: limit or len(slugs)]), 1
            ):
                if data is None:
                    fails.append(slug)
                else:
                    results[slug] = data
                if i % 20 == 0:
                    print(f"  {i}/{len(slugs)}")
        dst = RAW / names[kind][1]
        if limit:
            dst = RAW / f"_{kind}_{limit}_pages.json"
        dst.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"wrote {dst.name}: {len(results)} ok, {len(fails)} missing {fails[:8]}")


if __name__ == "__main__":
    main()
