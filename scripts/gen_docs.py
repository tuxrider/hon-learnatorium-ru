"""Генератор человекочитаемого Markdown: docs/README.md, docs/heroes/*.md, docs/items/*.md.

Запуск:  python scripts/gen_docs.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lib import (  # noqa: E402
    ATTR_RU, BASE_RU, BONUS_RU, DOCS, ROOT, TEAM_RU, Corpus, esc_md, md_paras, norm, num,
    repair, secs, write,
)

REL = "../../"


def title_ru(c, kind, key, en, suffix=None):
    """Заголовок вида «Русское имя (English)»; suffix — уровень реликвии."""
    ru = c.field(kind, key, "name", en) or en
    ru = ru.strip()
    if suffix:
        if suffix not in ru:
            ru = f"{ru} {suffix}"
        en = f"{en} {suffix}"
    if not ru or ru == en:
        return en
    return f"{ru} ({en})"


def stat_table(rows):
    out = ["| Параметр | Значение |", "| --- | --- |"]
    for k, v in rows:
        out.append(f"| {esc_md(k)} | {esc_md(v)} |")
    return out


def ms(v):
    """Миллисекунды игровых данных -> секунды."""
    if isinstance(v, (int, float)):
        return f"{v / 1000:g} сек"
    return repair(str(v))


def same(a, b):
    return norm(a) == norm(b)


def fmt_list(vals, conv=num, sep=" / "):
    if vals is None:
        return ""
    if not isinstance(vals, (list, tuple)):
        vals = [vals]
    out = [conv(v) for v in vals if v not in (None, "", [])]
    return sep.join(x for x in out if x)


# ---------------------------------------------------------------- герои
def hero_md(c, h):
    slug = h["slug"]
    en = h["name_en"]
    L = []
    icon = c.img(h.get("icon"), alt=en, rel=REL)
    if icon:
        L.append(f'<img src="{REL}images/heroes/{h["item_id"]}.webp" alt="{esc_md(en)}" width="220">')
        L.append("")
    L.append(f"# {title_ru(c, 'hero', slug, en)}")
    L.append("")
    roles = " · ".join(c.ru(f"role:{r}", r) for r in h.get("roles", []))
    tags = " · ".join(c.tag(t) for t in h.get("category_tags", []))
    diff = h.get("difficulty")
    meta = []
    if roles:
        meta.append(f"**Роли:** {roles}")
    if tags:
        meta.append(f"**Классы:** {tags}")
    if diff:
        meta.append(f"**Сложность:** {diff:g} из {h.get('difficulty_max') or 5}")
    if h.get("team"):
        meta.append(f"**Команда:** {TEAM_RU.get(h['team'], h['team'])}")
    if meta:
        L.append("> " + " · ".join(meta))
        L.append("")

    if h.get("lore_en"):
        L.append("## Легенда")
        L.append("")
        lore_ru = c.ru(f"hero:{slug}:lore", h["lore_en"])
        L.append(md_paras(lore_ru))
        L.append("")
        if not same(lore_ru, h["lore_en"]):
            L.append("<details><summary>Оригинал (EN)</summary>")
            L.append("")
            L.append(md_paras(h["lore_en"]))
            L.append("")
            L.append("</details>")
            L.append("")

    abilities = h.get("abilities", [])
    if abilities:
        L.append("## Способности")
        L.append("")
        tbl = ["| Клавиша | Способность | Тип |", "| --- | --- | --- |"]
        for a in abilities:
            nm = title_ru(c, "ability", a["string_key"] or a["name_en"], a["name_en"])
            kind = "ультимативная" if a.get("is_ultimate") else ("активная" if a.get("castable") else "пассивная")
            tbl.append(f"| {a.get('slot') or '—'} | {nm} | {kind} |")
        L += tbl
        L.append("")
        for a in abilities:
            L += ability_md(c, a, hero=h)

    rows = []
    attrs = h.get("attributes") or {}
    for key in ("strength", "agility", "intelligence"):
        v = attrs.get(key)
        if v:
            base, per = v[0], v[1] if len(v) > 1 else None
            txt = f"{base}" + (f" (+{per:g} с уровнем)" if per else "")
            rows.append((ATTR_RU.get(key.title(), key), txt))
    for key, label in BASE_RU.items():
        if key in (h.get("base") or {}):
            v = h["base"][key]
            if v is None or v == "":
                continue
            if key in ("attackActionTime", "attackCooldown", "turnRate"):
                txt = str(v)
            elif isinstance(v, (int, float)) and key in ("armor", "magicArmor", "healthRegen", "manaRegen"):
                txt = f"{v:g}"
            else:
                txt = num(v)
            rows.append((label, txt))
    if rows:
        L.append("## Стартовые характеристики")
        L.append("")
        L += stat_table(rows)
        L.append("")

    cards = h.get("stat_cards") or []
    if cards:
        L.append("## Витрина характеристик (со страницы героя)")
        L.append("")
        for card in cards:
            L.append(f"**{c.local(card.get('group'))}**")
            L.append("")
            L += stat_table([(c.local(r.get("label")), c.local(r.get("value")) if c.local(r.get("value")) != repair(str(r.get('value'))) else r.get("value")) for r in card.get("rows", [])])
            L.append("")

    ratings = h.get("role_ratings") or []
    if ratings:
        L.append("## Оценки ролей")
        L.append("")
        L += stat_table([(c.ru(f"role:{r['role']}", r["role"]), f"{r['score']} из {r['max']}") for r in ratings])
        L.append("")

    L.append("---")
    L.append("")
    L.append("## Технические данные")
    L.append("")
    L.append(f"- Внутреннее имя: `{h.get('game_name')}` · id: `{h.get('item_id')}`")
    L.append(f"- Источник: <{h.get('url')}>")
    L.append(f"- Файл описания способностей: `docs/abilities.md#{slug}`")
    L.append("")
    return "\n".join(L)


def ability_md(c, a, hero=None, rel=None):
    key = a.get("string_key") or a.get("game_name") or a.get("name_en")
    en = a.get("name_en") or ""
    L = []
    L.append(f"### {a.get('slot') or '•'} — {title_ru(c, 'ability', key, en)}")
    L.append("")
    if a.get("icon"):
        L.append(c.img(a["icon"], 80, esc_md(en), rel=rel or REL))
        L.append("")
    desc = a.get("description_extended_en") or a.get("description_en")
    if desc:
        body = (c.field("ability", key, "desc_full", a.get("description_extended_en") or "")
                or c.field("ability", key, "desc", desc))
        L.append(md_paras(body))
        L.append("")
        if not same(body, desc):
            L.append("<details><summary>Оригинал (EN)</summary>")
            L.append("")
            L.append(md_paras(desc))
            L.append("")
            L.append("</details>")
            L.append("")
    facts = []
    if a.get("mana_cost"):
        facts.append(("Расход маны", fmt_list(a["mana_cost"])))
    if a.get("cooldown"):
        facts.append(("Перезарядка", fmt_list(a["cooldown"], secs)))
    if a.get("cast_time"):
        ct = [v for v in a["cast_time"] if v]
        if ct:
            facts.append(("Время произнесения", fmt_list(ct, ms)))
    if a.get("range"):
        facts.append(("Дальность", fmt_list(a["range"])))
    if a.get("target_radius"):
        facts.append(("Радиус", fmt_list(a["target_radius"])))
    if a.get("max_charges"):
        facts.append(("Заряды", fmt_list(a["max_charges"], num)))
    if a.get("required_level"):
        facts.append(("Уровни изучения", fmt_list(a["required_level"], num)))
    if a.get("max_level"):
        facts.append(("Максимальный уровень", num(a["max_level"])))
    if a.get("status_effects"):
        facts.append(("Накладывает эффекты", ", ".join(f"`{s}`" for s in a["status_effects"])))
    if facts:
        L += stat_table(facts)
        L.append("")
    return L


# ---------------------------------------------------------------- предметы
def item_md(c, it):
    slug = it["slug"]
    en = it["name_en"]
    L = []
    if it.get("item_id"):
        L.append(f'<img src="{REL}images/items/{it["item_id"]}.webp" alt="{esc_md(en)}" width="160">')
        L.append("")
    L.append(f"# {title_ru(c, 'item', it['game_name'] or slug, en, it.get('tier'))}")
    L.append("")
    meta = []
    cost = it.get("cost") or 0
    cost_text = repair(it.get("cost_text") or "")
    if cost:
        meta.append(f"**Цена:** {num(cost)} золота")
    elif cost_text:
        meta.append(f"**Цена:** {cost_text} золота")
    elif not it.get("shop_categories"):
        meta.append("**В магазине не продаётся**")
    cats = c.shop_cats(it.get("shop_categories"))
    if cats:
        meta.append("**В магазине:** " + " · ".join(c.local(x) for x in cats))
    tags = it.get("categories") or []
    if tags:
        meta.append("**Классы:** " + " · ".join(c.tag(t) for t in tags))
    if it.get("tier"):
        meta.append(f"**Уровень реликвии:** {it['tier']}")
    if meta:
        L.append("> " + " · ".join(meta))
        L.append("")

    if it.get("description_en"):
        L.append("## Что это")
        L.append("")
        L.append(md_paras(c.ru_text(it["description_en"], f"item:{it['game_name']}:desc")))
        L.append("")
    if it.get("flavor_en"):
        L.append("## Как это работает")
        L.append("")
        L.append(md_paras(c.ru_text(it["flavor_en"], f"item:{it['game_name']}:flavor")))
        L.append("")

    tips = []
    translated_any = False
    known = {norm(it.get("description_en") or ""), norm(it.get("flavor_en") or "")}
    for sec in it.get("tooltip_sections") or []:
        head = repair(sec.get("heading") or "").strip()
        lines = []
        for ln in sec.get("lines") or []:
            txt = repair(ln.get("text") or "").strip()
            if not txt or ln.get("class", "").startswith("tooltip-activation-meta"):
                continue
            got = c.ru_text(txt, f"itemtip:{it['game_name']}:{len(tips) + len(lines)}")
            if norm(txt) in known and not txt.lower().startswith("+"):
                continue
            if not same(got, txt):
                translated_any = True
            lines.append(got)
        if not lines and not head:
            continue
        tips.append((head, lines))
    if tips:
        L.append("## Эффекты и описания")
        L.append("")
        for head, lines in tips:
            if head:
                L.append(f"### {c.ru('heading:' + head, c.local(head))}")
                L.append("")
            for ln in lines:
                L.append(f"- {ln}")
            if lines:
                L.append("")
        L.append("<details><summary>Оригинал (EN)</summary>" if translated_any else "<details><summary>Текст в игре (EN)</summary>")
        L.append("")
        for sec in it.get("tooltip_sections") or []:
            head = repair(sec.get("heading") or "").strip()
            if head:
                L.append(f"**{head}**")
            for ln in sec.get("lines") or []:
                t = repair(ln.get("text") or "").strip()
                if t:
                    L.append(f"- {t}")
            L.append("")
        L.append("</details>")
        L.append("")

    bonus_rows = []
    for k, v in (it.get("bonuses") or {}).items():
        if k not in BONUS_RU or not isinstance(v, list) or not v:
            continue
        vals = []
        for x in v:
            if isinstance(x, bool):
                continue
            vals.append(num(x))
        if vals:
            bonus_rows.append((BONUS_RU[k], " / ".join(vals)))
    if bonus_rows:
        L.append("## Бонусы к характеристикам")
        L.append("")
        L += stat_table(bonus_rows)
        L.append("")

    for label, field in (("Компоненты и рецепт", "components"), ("Во что собирается", "upgrades")):
        rows = []
        for comp in it.get(field) or []:
            nm = c.item_name_ru(comp.get("name") or "")
            rows.append((nm, repair(comp.get("cost") or "").rstrip("g ").strip() + " з." if repair(comp.get("cost") or "").strip() else "",
                       "рецепт" if comp.get("is_recipe") else ""))
        if rows:
            L.append(f"## {label}")
            L.append("")
            L.append("| Предмет | Цена | Примечание |")
            L.append("| --- | --- | --- |")
            for nm, cost_s, note in rows:
                L.append(f"| {esc_md(nm)} | {esc_md(cost_s)} | {note} |")
            L.append("")

    act = []
    if it.get("mana_cost"):
        act.append(("Расход маны", fmt_list(it["mana_cost"])))
    if it.get("cooldown"):
        act.append(("Перезарядка", fmt_list(it["cooldown"], secs)))
    if it.get("charge_cost"):
        act.append(("Цена заряда", fmt_list(it["charge_cost"])))
    if it.get("stock"):
        act.append(("Запас", fmt_list(it["stock"], num)))
    if act:
        L.append("## Активные эффекты")
        L.append("")
        L += stat_table(act)
        L.append("")

    L.append("---")
    L.append("")
    L.append("## Технические данные")
    L.append("")
    L.append(f"- Внутреннее имя: `{it.get('game_name')}` · id: `{it.get('item_id')}`")
    if it.get("url"):
        L.append(f"- Источник: <{it['url']}>")
    if not it.get("listed"):
        L.append("- В магазине обучения не отображается (служебный/устаревший предмет).")
    L.append("")
    return "\n".join(L)


def index_md(c, heroes, listed, hidden, done, total):
    from datetime import date
    ab = sum(len(h.get("abilities") or []) for h in heroes)
    pct = done * 100 // max(total, 1)
    L = [
        "# Heroes of Newerth — обучение на русском (Learnatorium)",
        "",
        "Полное описание героев и предметов с heroesofnewerth.com/ru/learnatorium, переведённое на русский язык.",
        f"Дата выгрузки данных: **{date.today():%d.%m.%Y}**. Источник: <https://heroesofnewerth.com/ru/learnatorium/>",
        "",
        "🌐 Онлайн-версия с поиском: <https://tuxrider.github.io/hon-learnatorium-ru/>",
        "",
        "> Важно: описания способностей и предметов в самом Learnatorium англоязычные. "
        "Русские тексты в этом каталоге сделаны переводом оригинальных строк игры "
        "(словарь терминов — [glossary.md](glossary.md)). Рядом с каждым переводом сохранён "
        "оригинал в свёрнутом блоке «Оригинал (EN)».",
        "",
        "## Что читать",
        "",
        "| Файл | Содержание |",
        "| --- | --- |",
        "| [heroes.md](heroes.md) | список всех героев со ссылками |",
        "| [heroes/<герой>.md](heroes/) | один герой: легенда, характеристики, все способности, оценки ролей |",
        "| [items.md](items.md) | список всех предметов с ценами и ссылками |",
        "| [items/<предмет>.md](items/) | один предмет: описание, эффекты, компоненты, во что собирается |",
        "| [abilities.md](abilities.md) | все способности одним текстом — удобно для поиска (Ctrl+F) |",
        "| [items-hidden.md](items-hidden.md) | служебные предметы без страницы в обучении |",
        "| [glossary.md](glossary.md) | словарь игровой терминологии EN → RU |",
        "| [_coverage.md](_coverage.md) | технический отчёт: что не удалось перевести |",
        "",
        "Для машинного чтения (агентами) сделан подкаталог [`ai/`](ai/README.md):",
        "`ai/corpus.jsonl` — параллельный корпус EN/RU по сегментам, `ai/heroes.json`, `ai/items.json`,",
        "`ai/abilities_all.json` — структурированные записи с русским текстом, `ai/index.json` — карты имён",
        "и счётчики; схема полей описана в [`ai/README.md`](ai/README.md). Статический сайт с поиском —",
        "[`../site/index.html`](../site/index.html) (открывается прямо с диска, без сервера).",
        "Как собирался весь каталог и как его пересобрать — в [`../README.md`](../README.md).",
        "",
        "## Объём",
        "",
        f"- героев: **{len(heroes)}**, описаний способностей героев: **{ab}**;",
        f"- предметов с полной страницей: **{len(listed)}**, служебных: **{len(hidden)}**;",
        f"- дополнительных способностей (нейтральные юниты, предметы, служебные): **{len(c.other_abilities)}**;",
        f"- переведённых текстовых сегментов: **{done} из {total}** ({pct}%);",
        "- все иконки сохранены локально в `../images/` (898 файлов).",
        "",
        "## Как устроены описания героев",
        "",
        "1. **Легенда** — сюжетный текст страницы героя.",
        "2. **Способности** — таблица клавиш и подробный блок на каждую: текст из игры, а затем числа "
        "(расход маны, перезарядка, дальность, уровни изучения) из игровых данных. Если способность меняет "
        "значения по уровням, порядок чисел совпадает с порядком уровней.",
        "3. **Стартовые характеристики** — из игровых данных (HeroTable), значения «база + прирост с уровнем».",
        "4. **Витрина характеристик** — то, что показывает сайт, с переведёнными названиями строк.",
        "5. **Оценки ролей** — субъективные оценки сайта (0–5) по каждой роли.",
        "",
        "## Ограничения",
        "",
        "- Числа соответствуют версии игры на дату выгрузки; баланс патчится, актуальность стоит сверять на сайте.",
        "- Гайды-сборки с сайта (heroGuides) сознательно не включены: это рекомендации игроков, а не описание игры.",
        "- У предметов без текста описания в игре остаются только строки характеристик — так и есть в оригинале.",
        "- Ссылки «компоненты / собирается во» даны названиями без ссылок: у части предметов нет стабильного slug.",
        "",
    ]
    return "\n".join(L) + "\n"


def main():
    c = Corpus()
    heroes = c.heroes
    items = c.items
    listed = [i for i in items if i.get("listed")]
    hidden = [i for i in items if not i.get("listed")]

    os.makedirs(os.path.join(DOCS, "heroes"), exist_ok=True)
    os.makedirs(os.path.join(DOCS, "items"), exist_ok=True)

    for h in heroes:
        write(os.path.join(DOCS, "heroes", h["slug"] + ".md"), hero_md(c, h))
    for it in listed:
        write(os.path.join(DOCS, "items", it["slug"] + ".md"), item_md(c, it))

    # ---- список героев
    L = ["# Герои Heroes of Newerth — описания на русском", ""]
    L.append(f"Всего героев: **{len(heroes)}**. Способностей описано: **{sum(len(h.get('abilities') or []) for h in heroes)}**.")
    L.append("")
    L.append("| Герой | Роли | Сложность | Команда | Файл |")
    L.append("| --- | --- | --- | --- | --- |")
    for h in sorted(heroes, key=lambda x: (x.get("team") or "", x["name_en"].lower())):
        ru = c.ru(f"hero:{h['slug']}:name", h["name_en"])
        roles = " · ".join(c.ru(f"role:{r}", r) for r in h.get("roles", []))
        L.append(
            f"| {esc_md(ru)} ({esc_md(h['name_en'])}) | {esc_md(roles)} | "
            f"{(h.get('difficulty') or 0):g} | {TEAM_RU.get(h.get('team'), h.get('team') or '')} | "
            f"[{h['slug']}.md](heroes/{h['slug']}.md) |"
        )
    write(os.path.join(DOCS, "heroes.md"), "\n".join(L) + "\n")

    # ---- список предметов
    L = ["# Предметы Heroes of Newerth — описания на русском", ""]
    L.append(f"Предметов с описанием: **{len(listed)}**, служебных (без страницы в обучении): **{len(hidden)}**.")
    L.append("")
    L.append("| Предмет | Цена | В магазине | Файл |")
    L.append("| --- | --- | --- | --- |")
    for it in sorted(listed, key=lambda x: (-(x.get("cost") or 0), x["name_en"].lower())):
        ru = title_ru(c, "item", it["game_name"] or it["slug"], it["name_en"], it.get("tier"))
        raw = it.get("cost") or 0
        cost = (num(raw) if raw else "") or repair(it.get("cost_text") or "")
        if not cost.strip():
            cost = "—"
        L.append(f"| {esc_md(ru)} | {cost} | "
                 f"{esc_md(' · '.join(c.shop_cats(it.get('shop_categories'))) or 'вне магазина')} | "
                 f"[{it['slug']}.md](items/{it['slug']}.md) |")
    write(os.path.join(DOCS, "items.md"), "\n".join(L) + "\n")

    # ---- все способности одним файлом (поиск по тексту)
    L = ["# Все способности Heroes of Newerth", ""]
    L.append("Сначала способности героев (по алфавиту имён героев), затем способности нейтральных юнитов, ")
    L.append("предметов и прочего. Формат: **русское название (English)** и текст описания.")
    L.append("")
    for h in sorted(heroes, key=lambda x: x["name_en"].lower()):
        slug = h["slug"]
        hname = c.ru(f"hero:{slug}:name", h["name_en"])
        L.append(f'<a id="{slug}"></a>')
        L.append("")
        L.append(f"## {hname} ({h['name_en']})")
        L.append("")
        for a in h.get("abilities") or []:
            L += ability_md(c, a, hero=h, rel="../")
    L.append("## Нейтральные юниты, предметы и служебные способности")
    L.append("")
    for a in c.other_abilities:
        L += ability_md(c, a, rel="../")
    write(os.path.join(DOCS, "abilities.md"), "\n".join(L) + "\n")

    # ---- служебные предметы списком
    if hidden:
        L = ["# Служебные предметы (нет страницы в обучении)", ""]
        for it in sorted(hidden, key=lambda x: x["name_en"].lower()):
            gname = it.get('game_name')
            iname = c.field("item", gname, "name", it["name_en"])
            L.append(f"- {iname} — {it['name_en']} (`{gname}`, id {it.get('item_id')})")
        write(os.path.join(DOCS, "items-hidden.md"), "\n".join(L) + "\n")

    # ---- покрытие перевода
    done, total = c.coverage_line()
    pct = done * 100 // max(total, 1)
    L = ["# Покрытие переводом", ""]
    L.append(f"- сегментов в корпусе: **{total}**")
    L.append(f"- переведено: **{done}** ({pct}%)")
    L.append(f"- файлов переводов: {len(c.tr_files)} ({', '.join(f'{n}={k}' for n, k in c.tr_files)})")
    if c.cov.missing:
        L.append("")
        L.append(f"## Без перевода: {len(c.cov.missing)} сегментов")
        L.append("")
        for sid in sorted(c.cov.missing):
            L.append(f"- `{sid}` — {repair(c.en.get(sid, ''))[:160]}")
    write(os.path.join(DOCS, "_coverage.md"), "\n".join(L) + "\n")

    write(os.path.join(DOCS, "README.md"), index_md(c, heroes, listed, hidden, done, total))
    gp = os.path.join(ROOT, "GLOSSARY.md")
    if os.path.exists(gp):
        write(os.path.join(DOCS, "glossary.md"), repair(open(gp, encoding="utf-8").read()))

    print(f"docs: heroes={len(heroes)} items={len(listed)} hidden={len(hidden)} "
          f"translated={done}/{total} missing_ids={len(c.cov.missing)}")


if __name__ == "__main__":
    main()
