"""Общие пути и константы проекта выгрузки Learnatorium (HoN Reborn)."""
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "raw"
BUILD = BASE / "build"
DOCS = BASE / "docs"
AI = BASE / "ai"
SITE = BASE / "site"
IMAGES = BASE / "images"

GAMEDATA_URLS = [
    # берём актуальный хеш из SSR-страницы, запасной вариант — прямой путь
    "https://heroesofnewerth.com/assets/gamedata-fd402de4803b.json",
]

SITE_ROOT = "https://heroesofnewerth.com"
LANG = "ru"
CDN = "https://gamestorage.juvio.com"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

# соответствует хелперам сайта: learnatoriumHelpers U()/W()/G()/q()
def slugify(name: str) -> str:
    import re

    s = name.lower()
    s = re.sub(r"['\u2019]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")
