"""Шаг 3. Слияние gamedata.json + распарсенного HTML в единную модель и
составление корпуса фрагментов для перевода.

Результат:
  build/entities.json — английский канон (герои, способности, предметы)
  build/segments.json — [{id, text, kind}] уникальные тексты для перевода
  build/merge_report.txt — сверка HTML/строк, покрытие, аномалии
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import BUILD, RAW  # noqa: E402
from expand import expand, norm  # noqa: E402

PRIMARY = {0: "Agility", 1: "Intelligence", 2: "Strength", 3: "Universal"}
TEAM = {"Legion": "Legion", "Hellbourne": "Hellbourne"}

g = json.loads((RAW / "gamedata.json").read_text(encoding="utf-8"))
hero_pages = json.loads((RAW / "hero_pages.json").read_text(encoding="utf-8"))
item_pages = json.loads((RAW / "item_pages.json").read_text(encoding="utf-8"))
index_items = json.loads((RAW / "index_items.json").read_text(encoding="utf-8"))

heroes_by_name = {h["name"]: h for h in g["heroes"]}
abilities_by_name = {a["name"]: a for a in g["abilities"]}
items_by_name = {i["name"]: i for i in g["items"]}
items_by_id = {i["id"]: i for i in g["items"]}

# Страницы обучения отдают иконку предмета с его игровым id в URL
# (.../items/3451/icon.webp). Это надёжнее совпадения по названию: у реликвий
# Жар-птицы translatedName содержит уровень ("Brimstone Plate\n^vTier II^*")
# и по имени страницы (без уровня) они не находились.
idx_item_id = {}
idx_icon = {}
for _x in index_items:
    _m = re.search(r"/items/(\d+)/", _x.get("icon") or "")
    if _m and _x.get("slug"):
        idx_item_id[_x["slug"]] = int(_m.group(1))
        idx_icon[_x["slug"]] = _x["icon"]
strings = g["strings"]
item_cats = g["itemCategories"]

report: list[str] = []
stats = {"abilities_ok": 0, "abilities_diff": 0, "items_ok": 0, "items_diff": 0}


def first(x, default=None):
    if isinstance(x, list):
        return x[0] if x else default
    return x if x is not None else default


def catlist(v):
    # Категории магазина/класса: значение может прийти одной строкой ("damage armor")
    # или строкой-мусором из одного слова ("phoenix"), которую нельзя разбирать по буквам.
    if not v:
        return []
    if isinstance(v, str):
        return [x for x in v.split() if len(x) > 1]
    out = []
    for x in v:
        for y in catlist(x):
            if y not in out:
                out.append(y)
    return out


def arr(x):
    return x if isinstance(x, list) else ([x] if x is not None else [])


def icon(x):
    u = first(x)
    return u if isinstance(u, str) else None


# ------------------------------------------------------------------ heroes
heroes = []
for slug, p in sorted(hero_pages.items(), key=lambda kv: kv[1]["name"].lower()):
    gh = next(
        (h for h in g["heroes"] if re.sub(r"^Hero_", "", h["name"]) == slug.replace("-", "")
         or h["translatedName"].lower() == p["name"].lower()),
        None,
    )
    if gh is None:  # уточняем по inventory-именам
        for h in g["heroes"]:
            if h["translatedName"].lower().strip() == p["name"].strip().lower():
                gh = h
                break
    ent = {
        "slug": slug,
        "name_en": p["name"],
        "url": p["url"],
        "roles": [r["role"] for r in p["roles"]],
        "role_icons": p["roles"],
        "category_tags": p["category_tags"],
        "difficulty": p.get("difficulty"),
        "difficulty_max": p.get("difficulty_max"),
        "lore_en": p["lore"],
        "stat_cards": p["stat_cards"],
        "role_ratings": p["role_ratings"],
        "game_name": gh["name"] if gh else None,
        "item_id": gh["id"] if gh else None,
        "team": gh.get("team") if gh else None,
        "primary_attribute": PRIMARY.get(gh.get("primaryAttribute")) if gh else None,
        "attributes": (
            {
                "strength": [gh.get("strength"), gh.get("strengthPerLevel")],
                "agility": [gh.get("agility"), gh.get("agilityPerLevel")],
                "intelligence": [gh.get("intelligence"), gh.get("intelligencePerLevel")],
            }
            if gh
            else None
        ),
        "base": (
            {
                k: first(gh.get(k))
                for k in (
                    "moveSpeed", "turnRate", "maxHealth", "healthRegen", "maxMana", "manaRegen",
                    "armor", "magicArmor", "attackRange", "attackDamageMin", "attackDamageMax",
                    "attackType", "attackActionTime", "attackCooldown", "sightRangeDay",
                    "sightRangeNight", "aggroRange", "combatType",
                )
            }
            if gh
            else None
        ),
        "icon": icon(gh.get("icon")) if gh else None,
        "portrait": icon(gh.get("portrait")) if gh else None,
        "abilities": [],
    }
    inv = [first(gh.get(f"inventory{i}")) for i in range(8)] if gh else []
    inv = [x for x in inv if x and x.startswith("Ability_")]
    for i, ab in enumerate(p["abilities"]):
        ga = abilities_by_name.get(inv[i]) if i < len(inv) else None
        key = ga["name"] if ga else None
        simple = expand(strings.get(f"{key}_description_simple", "")) if key else ""
        full = expand(strings.get(f"{key}_description", "")) if key else ""
        html_desc = ab["description"]
        if key:
            if norm(html_desc) == norm(simple) or not simple:
                stats["abilities_ok"] += 1
            else:
                stats["abilities_diff"] += 1
                report.append(f"ABILITY DIFF {key}: html={html_desc[:120]!r} str={simple[:120]!r}")
        ent["abilities"].append(
            {
                "slot": ab["slot"],
                "name_en": ab["name"],
                "string_key": key,
                "game_name": key,
                "item_id": ga["id"] if ga else None,
                "description_en": simple or html_desc,
                "description_extended_en": full if full and norm(full) != norm(simple) else None,
                "description_html": html_desc,
                "chips": ab["stats"],
                "badges": ab["badges"],
                "is_ultimate": bool(ab["slot_is_ultimate"]) or "Ultimate" in ab["badges"],
                "castable": "Castable" in ab["badges"],
                "icon": ab["icon"] or (icon(ga.get("icon")) if ga else None),
                "max_level": ga.get("maxLevel") if ga else None,
                "required_level": arr(ga.get("requiredLevel")) if ga else None,
                "mana_cost": arr(ga.get("manaCost")) if ga else None,
                "cooldown": [c / 1000 if isinstance(c, (int, float)) and c > 100 else c
                             for c in arr(ga.get("cooldownTime"))] if ga else None,
                "cast_time": arr(ga.get("castTime")) if ga else None,
                "range": arr(ga.get("castRange")) if ga else None,
                "target_radius": arr(ga.get("targetRadius")) if ga else None,
                "max_charges": first(ga.get("maxCharges")) if ga else None,
                "status_effects": arr(ga.get("statusEffectTooltip")) if ga else None,
            }
        )
    heroes.append(ent)

# ------------------------------------------------------------------ items
items = []
listed = set(item_pages)
for slug, p in sorted(item_pages.items(), key=lambda kv: kv[1]["name"].lower()):
    gi = items_by_id.get(idx_item_id.get(slug, -1))
    if gi is None:
        gi = items_by_name.get(f"Item_{re.sub(r'[^A-Za-z0-9]', '', slug).title()}")
    if gi is None:
        cand = [i for i in g["items"] if i["translatedName"].lower() == p["name"].lower()]
        gi = cand[0] if cand else None
    key = gi["name"] if gi else None
    tier = None
    if gi:
        tn = (gi.get("translatedName") or "").replace("^v", " ").replace("^*", " ")
        mt = re.search(r"Tier\s+(IV|III|II|I)\b", tn)
        tier = mt.group(1) if mt else None
    full = expand(strings.get(f"{key}_description", "")) if key else ""
    flavor = expand(strings.get(f"{key}_shop_flavor", "")) if key else ""
    simple = expand(strings.get(f"{key}_description_simple", "")) if key else ""
    html_all = " \n ".join(
        l["text"] for s in p["tooltip_sections"] for l in s["lines"] if "activation" not in l["class"]
    )
    ok = any(norm(full) == norm(x) or norm(flavor) == norm(x) or norm(simple) == norm(x)
             for x in [l["text"] for s in p["tooltip_sections"] for l in s["lines"]]) if key else False
    stats["items_ok" if ok else "items_diff"] += 1
    if not ok and key:
        report.append(f"ITEM DIFF {key}: html={html_all[:130]!r} str={full[:130]!r} flavor={flavor[:130]!r}")

    cats = catlist(item_cats.get(key) if key else None)
    bonus = {}
    if gi:
        for k, v in gi.items():
            if k in ("id", "name", "translatedName", "icon", "cost", "actionType",
                     "shopCategories", "components", "autoAssemble"):
                continue
            bonus[k] = arr(v)
    items.append(
        {
            "slug": slug,
            "name_en": p["name"],
            "url": p["url"],
            "game_name": key,
            "item_id": gi["id"] if gi else None,
            "cost": gi.get("cost") if gi else None,
            "cost_text": p["cost_text"],
            "shop_categories": arr(gi.get("shopCategories")) if gi else [],
            "categories": cats or [],
            "description_en": full,
            "flavor_en": flavor or simple,
            "tooltip_sections": p["tooltip_sections"],
            "components": p["components"],
            "upgrades": p["upgrades"],
            "bonuses": bonus,
            "action_type": gi.get("actionType") if gi else None,
            "cooldown": arr(gi.get("cooldownTime")) if gi else None,
            "mana_cost": arr(gi.get("manaCost")) if gi else None,
            "charge_cost": first(gi.get("chargeCost")) if gi else None,
            "stock": (
                {"initial": first(gi.get("initialStock")), "max": first(gi.get("maxStock")),
                 "restock_delay": first(gi.get("restockDelay"))}
                if gi and gi.get("maxStock") is not None
                else None
            ),
            "icon": (icon(gi.get("icon")) if gi else None) or idx_icon.get(slug),
            "tier": tier,
            "listed": True,
        }
    )

# не отображённые в индексе предметы — помечаем, в docs не идут
shown = {i["game_name"] for i in items}
for gi in g["items"]:
    if gi["name"] in shown:
        continue
    bonus = {k: arr(v) for k, v in gi.items()
             if k not in ("id", "name", "translatedName", "icon", "cost", "actionType",
                          "shopCategories", "components", "autoAssemble")}
    items.append(
        {
            "slug": None,
            "name_en": gi["translatedName"].split("\n")[0].strip(),
            "url": None,
            "game_name": gi["name"],
            "item_id": gi["id"],
            "cost": gi.get("cost"),
            "cost_text": str(gi.get("cost") or ""),
            "shop_categories": arr(gi.get("shopCategories")),
            "categories": catlist(item_cats.get(gi["name"])),
            "description_en": expand(strings.get(f"{gi['name']}_description", "")),
            "flavor_en": expand(strings.get(f"{gi['name']}_shop_flavor", ""))
            or expand(strings.get(f"{gi['name']}_description_simple", "")),
            "tooltip_sections": [],
            "components": [],
            "upgrades": [],
            "bonuses": bonus,
            "action_type": gi.get("actionType"),
            "cooldown": arr(gi.get("cooldownTime")),
            "mana_cost": arr(gi.get("manaCost")),
            "charge_cost": first(gi.get("chargeCost")),
            "stock": None,
            "icon": icon(gi.get("icon")),
            "listed": False,
        }
    )

# способности вне героев (нейтралы/предметные) — только для JSON-справочника
extra_abilities = []
used = {a["game_name"] for h in heroes for a in h["abilities"] if a["game_name"]}
for a in g["abilities"]:
    if a["name"] in used:
        continue
    simple = expand(strings.get(f"{a['name']}_description_simple", ""))
    name = strings.get(f"{a['name']}_name") or a["translatedName"]
    if not simple and not name:
        continue
    extra_abilities.append(
        {
            "game_name": a["name"],
            "name_en": name,
            "item_id": a["id"],
            "description_en": simple,
            "description_extended_en": expand(strings.get(f"{a['name']}_description", "")),
            "icon": icon(a.get("icon")),
            "max_level": a.get("maxLevel"),
            "mana_cost": arr(a.get("manaCost")),
            "cooldown": arr(a.get("cooldownTime")),
            "hero": None,
            "slot": None,
        }
    )

BUILD.mkdir(parents=True, exist_ok=True)
(BUILD / "entities.json").write_text(
    json.dumps({"heroes": heroes, "items": items, "other_abilities": extra_abilities},
               ensure_ascii=False, indent=1),
    encoding="utf-8",
)

# ------------------------------------------------------------- сегменты перевода
segments: dict[str, str] = {}  # id -> text
seen: dict[str, str] = {}      # text -> id


def add(seg_id: str, text: str, kind: str) -> None:
    """Сегмент текста. Один текст = один сегмент (переvod переиспользуется).
    Если под тем же id уже лежит ДРУГОЙ текст (в игре служебные имена вроде
    Ability_AttributeBoost носят несколько способностей), второму создаётся
    собственный id — иначе генератор подставит перевод чужой записи."""
    t = (text or "").strip()
    if len(t) < 2:
        return
    key = norm(t)
    if key in seen:
        return
    if seg_id in segments and norm(segments[seg_id]) != key:
        n = 2
        while f"{seg_id}#{n}" in segments:
            n += 1
        seg_id = f"{seg_id}#{n}"
    seen[key] = seg_id
    segments[seg_id] = t


for h in heroes:
    add(f"hero:{h['slug']}:name", h["name_en"], "name")
    add(f"hero:{h['slug']}:lore", h["lore_en"], "lore")
    for r in h["roles"]:
        add(f"role:{r}", r, "role")
    for t in h["category_tags"]:
        add(f"tag:{t}", t, "tag")
    for a in h["abilities"]:
        add(f"ability:{a['game_name'] or a['name_en']}:name", a["name_en"], "name")
        add(f"ability:{a['game_name'] or a['name_en']}:desc", a["description_en"], "desc")
        if a.get("description_extended_en"):
            add(f"ability:{a['game_name'] or a['name_en']}:desc_full",
                a["description_extended_en"], "desc")

headings: set[str] = set()
for it in items:
    add(f"item:{it['game_name'] or it['slug']}:name", it["name_en"], "name")
    if it["description_en"]:
        add(f"item:{it['game_name']}:desc", it["description_en"], "desc")
    if it["flavor_en"] and norm(it["flavor_en"]) != norm(it["description_en"]):
        add(f"item:{it['game_name']}:flavor", it["flavor_en"], "flavor")
    for si, s in enumerate(it["tooltip_sections"]):
        if s["heading"]:
            headings.add(s["heading"])
        for li, l in enumerate(s["lines"]):
            if "activation" in l["class"]:
                continue
            # id строки — позиция в подсказке, а не счётчик сегментов: иначе любой
            # новый сегмент сдвигает все остальные id и обнуляет переводы
            add(f"itemtip:{it['game_name']}:{si}.{li}", l["text"], "desc")

for a in extra_abilities:
    add(f"ability:{a['game_name']}:name", a["name_en"], "name")
    if a["description_en"]:
        add(f"ability:{a['game_name']}:desc", a["description_en"], "desc")
    if a.get("description_extended_en") and norm(a["description_extended_en"]) != norm(a["description_en"]):
        add(f"ability:{a['game_name']}:desc_full", a["description_extended_en"], "desc")

for hd in sorted(headings):
    add(f"heading:{hd}", hd, "heading")

segs = [{"id": k, "text": v} for k, v in segments.items()]
segs.sort(key=lambda s: s["id"])
(BUILD / "segments.json").write_text(json.dumps(segs, ensure_ascii=False, indent=1), encoding="utf-8")

sizes = {"names": sum(len(s["text"]) for s in segs if s["id"].endswith(":name")),
         "lore": sum(len(s["text"]) for s in segs if ":lore" in s["id"]),
         "desc": sum(len(s["text"]) for s in segs if ":desc" in s["id"] or ":flavor" in s["id"] or s["id"].startswith("itemtip")),
         "total": sum(len(s["text"]) for s in segs)}
report.append("")
report.append(f"heroes {len(heroes)} | items {len(items)} | abilities(hero) "
              f"{sum(len(h['abilities']) for h in heroes)} | other abilities {len(extra_abilities)}")
report.append(f"ability html/strings: ok={stats['abilities_ok']} diff={stats['abilities_diff']}")
report.append(f"item html/strings:    ok={stats['items_ok']} diff={stats['items_diff']}")
report.append(f"segments: {len(segs)}, {sizes}")
(BUILD / "merge_report.txt").write_text("\n".join(report), encoding="utf-8")
print("segments:", len(segs), sizes)
print("ability ok/diff:", stats)
