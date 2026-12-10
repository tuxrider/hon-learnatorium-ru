"""Генератор машинного слоя: ai/*.json, ai/*.jsonl — структурированные данные с русским текстом.

Запуск:  python scripts/gen_ai.py
"""
import json
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lib import (  # noqa: E402
    AI, BONUS_RU, ROOT, Corpus, norm, num, repair, secs,
)

REL = "../"


def ms(v):
    if isinstance(v, (int, float)):
        return f"{v / 1000:g} сек"
    return repair(str(v))


def out_path(*p):
    return os.path.join(AI, *p)


def dump(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    return path


def icon_local(c, url):
    return c.image_map.get(url)


def ability_record(c, a, hero=None):
    key = a.get("string_key") or a.get("game_name") or a.get("name_en")
    en_name = a.get("name_en")
    desc_en = a.get("description_extended_en") or a.get("description_en")
    desc_ru = (c.field("ability", key, "desc_full", a.get("description_extended_en") or "")
               or c.field("ability", key, "desc", desc_en))
    cooldown = a.get("cooldown") or []
    cast_time = [v / 1000 if isinstance(v, (int, float)) else v for v in (a.get("cast_time") or [])]
    return {
        "key": key,
        "slot": a.get("slot"),
        "name_ru": c.field("ability", key, "name", en_name),
        "name_en": en_name,
        "hero": (hero or {}).get("slug"),
        "hero_game_name": (hero or {}).get("game_name"),
        "kind": ("ultimate" if a.get("is_ultimate") else "active" if a.get("castable") else "passive"),
        "desc_ru": desc_ru,
        "desc_en": repair(desc_en or ""),
        "mana_cost": a.get("mana_cost") or [],
        "cooldown": cooldown,
        "cast_time": a.get("cast_time") or [],
        "cast_time_text": [ms(v) for v in (a.get("cast_time") or [])],
        "range": a.get("range") or [],
        "target_radius": a.get("target_radius") or [],
        "max_charges": a.get("max_charges"),
        "max_level": a.get("max_level"),
        "required_level": a.get("required_level") or [],
        "status_effects": a.get("status_effects") or [],
        "badges": a.get("badges") or [],
        "icon_url": a.get("icon"),
        "icon_file": icon_local(c, a.get("icon")),
        "translated": bool(desc_ru and norm(desc_ru) != norm(desc_en)),
    }


def hero_record(c, h):
    slug = h["slug"]
    lore_en = h.get("lore_en") or ""
    lore_ru = c.ru(f"hero:{slug}:lore", lore_en)
    rec = {
        "slug": slug,
        "name_ru": c.ru(f"hero:{slug}:name", h["name_en"]),
        "name_en": h["name_en"],
        "game_name": h.get("game_name"),
        "id": h.get("item_id"),
        "team": h.get("team"),
        "roles": [c.ru(f"role:{r}", r) for r in h.get("roles", [])],
        "roles_en": h.get("roles", []),
        "tags": [c.tag(t) for t in h.get("category_tags", [])],
        "tags_en": h.get("category_tags", []),
        "difficulty": h.get("difficulty"),
        "difficulty_max": h.get("difficulty_max"),
        "primary_attribute": h.get("primary_attribute"),
        "attributes": h.get("attributes"),
        "base": h.get("base"),
        "lore_ru": lore_ru,
        "lore_en": repair(lore_en),
        "stat_cards": [
            {"group_en": card.get("group"), "group_ru": c.local(card.get("group")),
             "rows": [{"label_en": r.get("label"), "label_ru": c.local(r.get("label")),
                       "value": r.get("value"), "value_ru": c.local(r.get("value"))} for r in card.get("rows", [])]}
            for card in (h.get("stat_cards") or [])
        ],
        "role_ratings": [
            {"role_en": r["role"], "role_ru": c.ru(f"role:{r['role']}", r["role"]),
             "score": r["score"], "max": r["max"]} for r in (h.get("role_ratings") or [])
        ],
        "abilities": [ability_record(c, a, hero=h) for a in (h.get("abilities") or [])],
        "icon_url": h.get("icon"),
        "icon_file": icon_local(c, h.get("icon")),
        "source_url": h.get("url"),
    }
    return rec


def item_record(c, it):
    g = it.get("game_name") or it["slug"]
    desc_en = repair(it.get("description_en") or "")
    flavor_en = repair(it.get("flavor_en") or "")
    desc_ru = c.ru_text(desc_en, f"item:{g}:desc") if desc_en else ""
    flavor_ru = c.ru_text(flavor_en, f"item:{g}:flavor") if flavor_en else ""
    tooltips = []
    for sec in it.get("tooltip_sections") or []:
        head_en = repair(sec.get("heading") or "").strip()
        lines = []
        for ln in sec.get("lines") or []:
            t = repair(ln.get("text") or "").strip()
            cls = ln.get("class") or ""
            if not t:
                continue
            if cls.startswith("tooltip-activation-meta"):
                continue
            ru = c.ru_text(t, None)
            lines.append({"class": cls, "en": t, "ru": ru,
                          "translated": bool(ru and norm(ru) != norm(t))})
        if not lines and not head_en:
            continue
        tooltips.append({"heading_en": head_en, "heading_ru": (c.ru(f"heading:{head_en}", head_en) if head_en else ""), "lines": lines})
    bonuses = {}
    for k, v in (it.get("bonuses") or {}).items():
        if k in BONUS_RU and isinstance(v, list) and v and not any(isinstance(x, bool) for x in v):
            bonuses[k] = {"label_ru": BONUS_RU[k], "values": [num(x) for x in v]}
    comps = [{"name_en": x.get("name"), "name_ru": c.item_name_ru(x.get("name") or ""),
              "cost": repair(x.get("cost") or ""), "icon_url": x.get("icon"),
              "icon_file": icon_local(c, x.get("icon")), "is_recipe": bool(x.get("is_recipe"))}
             for x in (it.get("components") or [])]
    ups = [{"name_en": x.get("name"), "name_ru": c.item_name_ru(x.get("name") or ""),
            "cost": repair(x.get("cost") or ""), "icon_url": x.get("icon"),
            "icon_file": icon_local(c, x.get("icon"))} for x in (it.get("upgrades") or [])]
    cost_text = repair(it.get("cost_text") or "")
    return {
        "slug": it["slug"],
        "name_ru": c.field("item", g, "name", it["name_en"])
        + ("" if not it.get("tier") or it["tier"] in c.field("item", g, "name", it["name_en"]) else " " + it["tier"]),
        "name_en": it["name_en"] + (" " + it["tier"] if it.get("tier") else ""),
        "game_name": it.get("game_name"),
        "id": it.get("item_id"),
        "tier": it.get("tier"),
        "cost": it.get("cost") or 0,
        "cost_text": cost_text,
        "shop_categories": c.shop_cats(it.get("shop_categories")),
        "shop_categories_en": it.get("shop_categories") or [],
        "tags": [c.tag(t) for t in (it.get("categories") or [])],
        "tags_en": it.get("categories") or [],
        "desc_ru": desc_ru,
        "desc_en": desc_en,
        "flavor_ru": flavor_ru,
        "flavor_en": flavor_en,
        "tooltips": tooltips,
        "bonuses": bonuses,
        "components": comps,
        "upgrades": ups,
        "mana_cost": it.get("mana_cost") or [],
        "cooldown": it.get("cooldown") or [],
        "charge_cost": it.get("charge_cost"),
        "stock": it.get("stock"),
        "action_type": it.get("action_type"),
        "icon_url": it.get("icon"),
        "icon_file": icon_local(c, it.get("icon")),
        "source_url": it.get("url"),
        "listed": bool(it.get("listed")),
    }


def main():
    c = Corpus()
    heroes = [hero_record(c, h) for h in c.heroes]
    items = [item_record(c, it) for it in c.items]
    others = [ability_record(c, a) for a in c.other_abilities]

    dump(out_path("heroes.json"), heroes)
    dump(out_path("items.json"), items)
    dump(out_path("abilities.json"), others)

    flat_ab = [a for h in heroes for a in h["abilities"]] + others
    dump(out_path("abilities_all.json"), flat_ab)

    with open(out_path("corpus.jsonl"), "w", encoding="utf-8", newline="\n") as fh:
        for r in build_corpus(c, heroes, items):
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    en2ru, ru2en = {}, {}
    for r in build_corpus(c, heroes, items):
        if r["translated"]:
            en2ru.setdefault(norm(r["en"]), r["ru"])
            ru2en.setdefault(norm(r["ru"]), r["en"])
    dump(out_path("en2ru.json"), en2ru)
    dump(out_path("ru2en.json"), ru2en)

    idx = {
        "generated": str(date.today()),
        "source": "https://heroesofnewerth.com/ru/learnatorium/",
        "counts": {
            "heroes": len(heroes),
            "hero_abilities": sum(len(h["abilities"]) for h in heroes),
            "other_abilities": len(others),
            "items": len(items),
            "items_listed": sum(1 for i in items if i["listed"]),
            "corpus_segments": len(c.en),
            "translated_segments": sum(1 for k in c.en if k in c.tr),
            "images_downloaded": len(c.image_map),
        },
        "hero_by_en": {h["name_en"].lower(): h["slug"] for h in heroes},
        "hero_by_ru": {h["name_ru"].lower(): h["slug"] for h in heroes},
        "hero_by_game": {h["game_name"]: h["slug"] for h in heroes if h.get("game_name")},
        "item_by_en": {},
        "item_by_ru": {},
        "item_by_game": {},
        "ability_by_en": {},
        "ability_by_ru": {},
        "ability_by_game": {},
        "files": {
            "heroes.json": "112 героев: лор, характеристики, способности, оценки ролей (RU + EN)",
            "items.json": "210 предметов: описания, эффекты, компоненты, бонусы (RU + EN)",
            "abilities_all.json": "все способности одним списком, поле hero = slug героя",
            "corpus.jsonl": "параллельный EN/RU корпус по сегментам (для обучения и поиска)",
            "en2ru.json / ru2en.json": "нормализованные словари соответствий текст→текст",
            "index.json": "этот файл: счётчики и карты имён",
            "README.md": "пояснение схемы для ИИ-агента",
        },
    }
    for i in items:
        idx["item_by_en"][i["name_en"].lower()] = i["slug"]
        idx["item_by_ru"][i["name_ru"].lower()] = i["slug"]
        if i.get("game_name"):
            idx["item_by_game"][i["game_name"]] = i["slug"]
    for a in flat_ab:
        idx["ability_by_en"][a["name_en"].lower()] = a["key"]
        idx["ability_by_ru"][a["name_ru"].lower()] = a["key"]
        if a.get("key"):
            idx["ability_by_game"][a["key"]] = a.get("hero") or ""
    dump(out_path("index.json"), idx)

    write_ai_readme(c, idx)
    tr_segments = idx["counts"]["translated_segments"]
    print(f"ai: heroes={len(heroes)} items={len(items)} abilities={len(flat_ab)} "
          f"translated={tr_segments}/{len(c.en)}")


def row(c, kind, sid, en, ctx):
    """Одна строка параллельного корпуса."""
    en = repair(en or "")
    ru = c.tr.get(sid) if sid else None
    if ru is None:
        ru = c.tr.get(c.by_norm.get(norm(en), ""), None)
    return {
        "id": sid or f"text:{norm(en)[:48]}",
        "kind": kind,
        "en": en,
        "ru": ru or en,
        "translated": bool(ru),
        "context": ctx,
    }


def build_corpus(c, heroes, items):
    rows = []
    for h in c.heroes:
        slug = h["slug"]
        rows.append(row(c, "hero_name", f"hero:{slug}:name", h["name_en"], {"slug": slug, "game_name": h.get("game_name")}))
        if h.get("lore_en"):
            rows.append(row(c, "hero_lore", f"hero:{slug}:lore", h["lore_en"], {"slug": slug, "name": h["name_en"]}))
        for a in h.get("abilities") or []:
            key = a.get("string_key")
            rows.append(row(c, "ability_name", f"ability:{key}:name", a.get("name_en"),
                            {"slug": slug, "game_name": key, "slot": a.get("slot")}))
            en = a.get("description_extended_en") or a.get("description_en") or ""
            if en:
                sid = f"ability:{key}:desc_full" if f"ability:{key}:desc_full" in c.en else f"ability:{key}:desc"
                rows.append(row(c, "ability_desc", sid, en, {"slug": slug, "game_name": key,
                                                            "slot": a.get("slot"), "ability": a.get("name_en")}))
    for it in c.items:
        g = it.get("game_name") or it["slug"]
        rows.append(row(c, "item_name", f"item:{g}:name" if f"item:{g}:name" in c.en else None,
                        it["name_en"], {"slug": it["slug"], "game_name": g}))
        for fld, kind in (("description_en", "item_desc"), ("flavor_en", "item_flavor")):
            en = repair(it.get(fld) or "")
            if en:
                rows.append(row(c, kind, None, en, {"slug": it["slug"], "game_name": g}))
        n = 0
        for sec in it.get("tooltip_sections") or []:
            for ln in sec.get("lines") or []:
                t = repair(ln.get("text") or "").strip()
                if not t or (ln.get("class") or "").startswith("tooltip-activation-meta"):
                    continue
                rows.append(row(c, "item_tip", f"itemtip:{g}:{n}", t,
                                {"slug": it["slug"], "game_name": g, "heading": repair(sec.get("heading") or "")}))
                n += 1
    for a in c.other_abilities:
        key = a.get("string_key") or a.get("game_name")
        en = a.get("description_extended_en") or a.get("description_en") or ""
        rows.append(row(c, "other_ability_name", f"ability:{key}:name", a.get("name_en"), {"game_name": key}))
        if en:
            sid = f"ability:{key}:desc_full" if f"ability:{key}:desc_full" in c.en else f"ability:{key}:desc"
            rows.append(row(c, "other_ability_desc", sid, en, {"game_name": key}))
    for sid in sorted(c.en):
        kind = sid.split(":")[0]
        if kind in ("role", "tag", "heading"):
            rows.append(row(c, kind, sid, c.en[sid], {}))
    seen, uniq = set(), []
    for r in rows:
        k = (r["id"], r["kind"])
        if k in seen:
            continue
        seen.add(k)
        uniq.append(r)
    return uniq


def write_ai_readme(c, idx):
    n = idx["counts"]
    txt = f"""# Машинный слой справочника Heroes of Newerth (RU)

Данные выгружены из <https://heroesofnewerth.com/ru/learnatorium/> {idx['generated']}.
Игровые тексты на сайте англоязычные (русская локализация сайта переводит только интерфейс),
поэтому русские строки получены переводом по фиксированному словарю терминов (`../GLOSSARY.md`).

## Файлы

| Файл | Что внутри |
| --- | --- |
| `heroes.json` | массив из {n['heroes']} объектов героя |
| `items.json` | массив из {n['items']} объектов предмета ({n['items_listed']} с страницей в обучении) |
| `abilities_all.json` | плоский список всех способностей ({n['hero_abilities']} у героев + {n['other_abilities']} у нейтралов/предметов) |
| `corpus.jsonl` | параллельный корпус: по строке на текстовый сегмент |
| `en2ru.json`, `ru2en.json` | соответствие нормализованных текстов |
| `index.json` | счётчики и карты имён (EN/RU → slug / game name) |

## Схема записи героя (`heroes.json`)

- `slug` — адрес страницы: `docs/heroes/<slug>.md`, `site/heroes/<slug>.html`;
- `name_ru`, `name_en`, `game_name` (`Hero_Accursed`), `id` — числовой id в игре;
- `team` — `Hellbourne` / `Legion`; `roles[]`, `tags[]` — русские названия, `roles_en`, `tags_en` — оригинал;
- `difficulty` — оценка сложности от 0 до `difficulty_max`;
- `attributes` — `{{"strength": [база, прирост_за_уровень], ...}}`;
- `base` — стартовые показатели из игровых данных (скорость, броня, урон и т. д.);
- `lore_ru` / `lore_en` — сюжетный текст страницы героя;
- `abilities[]` — см. схему способности ниже, порядок = Q, W, E, R (у Behemoth и Devourer пять способностей);
- `stat_cards[]`, `role_ratings[]` — витрина характеристик и оценки ролей со страницы сайта;
- `icon_file` — локальный путь к иконке (`images/heroes/342.webp`), `icon_url` — оригинальный адрес.

## Схема способности (`abilities_all.json`)

`key` (имя в игровых данных, например `Ability_Accursed1`), `slot`, `name_ru`, `name_en`,
`hero` (slug владельца, `null` для нейтралов и предметов), `kind` (`active` / `passive` / `ultimate`),
`desc_ru`, `desc_en`, `mana_cost[]`, `cooldown[]` (секунды), `cast_time[]` (миллисекунды) и
`cast_time_text[]` (готовая строка), `range[]`, `target_radius[]`, `max_charges`, `max_level`,
`required_level[]` (уровни героя для изучения), `status_effects[]` (внутренние имена `State_*`),
`icon_file`, `icon_url`, `translated`.

Числовые массивы идут по уровням способности: первый элемент — уровень 1. Пустой массив — поле не задано.

## Схема предмета (`items.json`)

`slug`, `name_ru`, `name_en`, `game_name` (`Item_AbyssalSkull`), `id`, `cost` (золото),
`cost_text` (строка цены с страницы), `shop_categories[]` (где продаётся), `tags[]`,
`desc_ru`/`desc_en` (служебное описание, например про разборку), `flavor_ru`/`flavor_en`
(то, что показывает игра в описании), `tooltips[]` — блоки тултипа с построчным переводом
(`heading_en`/`heading_ru`, `lines[]` с `en`, `ru`, `class`), `bonuses{{}}` — числовые бонусы из
игровых данных с русскими подписями, `components[]` (из чего собирается, включая рецепт; `name_en` + `name_ru`),
`upgrades[]` (во что собирается), `mana_cost`, `cooldown`, `charge_cost`, `stock`,
`action_type` (код из игры), `icon_file`, `listed`.

## Как искать

1. Название: таблицы `hero_by_en`, `hero_by_ru`, `item_by_*`, `ability_by_*` в `index.json`.
2. По смыслу: читать `corpus.jsonl` (`kind` = `ability_desc`, `item_tip`, `hero_lore`, …) и контекст в поле `context`.
3. Если `translated: false` — перевод сегмента не загружен, в `ru` лежит оригинал; полный список в `../docs/_coverage.md`.

## Ограничения

- Числа соответствуют игре на дату выгрузки; баланс меняется с патчами.
- Гайды-сборки игроков (99 штук) в слой не включены намеренно.
- Строки интерфейса (например `+24 Attack Damage`) переведены по словарю терминов, а не взяты из русской
  локализации игры — её у этой версии клиента нет.
"""
    with open(out_path("README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)


if __name__ == "__main__":
    main()
