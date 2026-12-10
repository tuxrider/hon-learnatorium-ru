"""Общие утилиты генераторов: загрузка сущностей, переводов, чистка текста, форматирование.

Тексты переводов ищутся по id сегмента (build/segments.json); при отсутствии
перевода используется оригинал и запись помечается в Coverage.
"""
import html
import json
import os
import re
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
RAW = os.path.join(ROOT, "raw")
DOCS = os.path.join(ROOT, "docs")
AI = os.path.join(ROOT, "docs", "ai")
IMAGES = os.path.join(ROOT, "images")
SITE = os.path.join(ROOT, "site")

ATTR_RU = {
    "Strength": "Сила",
    "Agility": "Ловкость",
    "Intelligence": "Интеллект",
    "Universal": "Универсальный",
}
TEAM_RU = {"Hellbourne": "Адские орды", "Legion": "Легион", "Vault": "Хранилище", "Other": "Прочее"}
LABEL_RU = {
    "Primary Attribute": "Основная характеристика",
    "Base Strength": "Базовая сила",
    "Base Agility": "Базовая ловкость",
    "Base Intelligence": "Базовый интеллект",
    "Attack Type": "Тип атаки",
    "Attack Range": "Дальность атаки",
    "Attack Animation": "Анимация атаки",
    "Attack Damage": "Урон от атаки",
    "Armor": "Броня",
    "Magic Armor": "Магическая броня",
    "Base Health Regen": "Базовая регенерация здоровья",
    "Base Mana Regen": "Базовая регенерация маны",
    "Health": "Здоровье",
    "Max Health": "Максимум здоровья",
    "Mana": "Мана",
    "Max Mana": "Максимум маны",
    "Move Speed": "Скорость передвижения",
    "Turn Rate": "Скорость поворота",
    "Sight Range": "Дальность обзора",
    "Aggro Range": "Радиус агрессии",
    "Attack Speed": "Скорость атаки",
    "Inventory": "Способности",
    "Attributes": "Характеристики",
    "Attack": "Атака",
    "Defense": "Защита",
    "Vitality": "Живучесть",
    "Movement": "Передвижение",
    "Melee": "ближний бой",
    "Ranged": "дальний бой",
    "phoenix": "Жар-птица",
    "damage": "урон",
    "armor": "броня",
    "magic": "магия",
    "utility": "подсобное",
    "consumable": "расходник",
    "consumables": "расходники",
    "boots": "ботинки",
    "supportive": "поддержка",
    "defense": "защита",
    "enchantment": "зачарование",
    "initiation": "инициация",
    "Hero": "герой",
    "Creep": "крип",
    "Neutral": "нейтральный",
}
BASE_RU = {
    "moveSpeed": "Скорость передвижения",
    "turnRate": "Скорость поворота",
    "maxHealth": "Здоровье",
    "healthRegen": "Регенерация здоровья",
    "maxMana": "Мана",
    "manaRegen": "Регенерация маны",
    "armor": "Броня",
    "magicArmor": "Магическая броня",
    "attackRange": "Дальность атаки",
    "attackDamageMin": "Урон от атаки (мин.)",
    "attackDamageMax": "Урон от атаки (макс.)",
    "attackActionTime": "Анимация атаки",
    "attackCooldown": "Перезарядка атаки",
    "sightRangeDay": "Обзор (день)",
    "sightRangeNight": "Обзор (ночь)",
    "aggroRange": "Радиус агрессии",
    "combatType": "Тип боя",
    "attackType": "Тип атаки",
}
BONUS_RU = {
    "damage": "Урон от атаки",
    "armor": "Броня",
    "magicArmor": "Магическая броня",
    "health": "Здоровье",
    "maxHealth": "Здоровье",
    "mana": "Мана",
    "maxMana": "Мана",
    "strength": "Сила",
    "agility": "Ловкость",
    "intelligence": "Интеллект",
    "healthRegen": "Регенерация здоровья",
    "manaRegen": "Регенерация маны",
    "moveSpeed": "Скорость передвижения",
    "attackSpeed": "Скорость атаки",
    "attackRange": "Дальность атаки",
    "castSpeed": "Скорость произнесения",
    "cooldownReduction": "Сокращение перезарядки",
    "allAttributes": "Все характеристики",
    "primaryAttribute": "Основная характеристика",
    "manaCostReduction": "Сокращение расхода маны",
    "lifesteal": "Вампиризм",
    "spellLifesteal": "Магический вампиризм",
    "evasion": "Уклонение",
    "blockChance": "Шанс блока",
    "criticalChance": "Шанс критического удара",
    "criticalMultiplier": "Множитель критического удара",
    "armorPenetration": "Пробивание брони",
    "magicPenetration": "Пробивание магии",
    "sightRange": "Дальность обзора",
}

_MOJI = re.compile(r"[ÂÃ]|â€")


def repair(s):
    """Чинит latin-1/utf-8 кашу, HTML-сущности и неразрывные пробелы."""
    if not isinstance(s, str):
        return s
    # «1Â 200» — остаток UTF-8 пробела-тысячникa, уже превращённого в обычный пробел
    if "\u00c2" in s:
        s = re.sub("(?<=\\d)\u00c2\\s*", " ", s)
    if "&" in s:
        s2 = html.unescape(s)
        if s2 != s:
            s = s2
    if _MOJI.search(s):   # до замены \xa0: «Â\xa0» — это один неразрывный пробел в UTF-8
        try:
            fixed = s.encode("latin-1").decode("utf-8").replace("\xa0", " ")
            if not _MOJI.search(fixed):
                return fixed
        except Exception:
            pass
    if "\xa0" in s:
        s = s.replace("\xa0", " ")
    return s


def norm(s):
    """Нормализация текста для поиска: без разметки ^..^, с одним пробелом."""
    s = repair(str(s or ""))
    s = re.sub(r"\^[0-9a-z!*]{0,3}\^?", "", s)
    s = s.replace("\r", " ").replace("\n", " ")
    s = unicodedata.normalize("NFC", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def num(v):
    """Красивое число: 1500 -> 1 900, 0.5 -> 0.5."""
    if v is None:
        return ""
    if isinstance(v, bool):
        return "да" if v else "нет"
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    if isinstance(v, int):
        return f"{v:,}".replace(",", " ")
    return str(v)


def secs(v):
    """Миллисекунды -> секунды, либо готовая строка."""
    if v is None:
        return ""
    if isinstance(v, (int, float)):
        if v >= 1000:
            v = v / 1000.0
        return f"{round(float(v), 2):g} сек"
    return repair(str(v))


class Coverage:
    def __init__(self):
        self.missing = {}
        self.used = set()

    def miss(self, sid):
        self.missing[sid] = self.missing.get(sid, 0) + 1


def clean_name(s):
    """Имя предмета/героя — одна строка.

    Игровые имена реликвий Жар-птицы идут как «Brimstone Plate\\n^vTier II^*»,
    перевод сохраняет вторую строку («Уровень II») — сворачиваем её в суффикс:
    «Серная пластина II».
    """
    lines = [x.strip() for x in (s or "").split("\n") if x.strip()]
    if not lines:
        return ""
    if len(lines) == 1:
        return lines[0]
    m = re.match(r"(?i)^(?:уровень|tier|ур)\.?\s+(IV|III|II|I|\d+)$", lines[1])
    if m:
        return f"{lines[0]} {m.group(1)}"
    return " ".join(lines)


class Corpus:
    def __init__(self, load_images=True):
        self.entities = json.load(open(os.path.join(BUILD, "entities.json"), encoding="utf-8"))
        segs = json.load(open(os.path.join(BUILD, "segments.json"), encoding="utf-8"))
        self.en = {s["id"]: s["text"] for s in segs}
        self.by_norm = {}
        for sid, t in self.en.items():
            self.by_norm.setdefault(norm(t), sid)
        self.tr = {}
        self.tr_files = []
        tdir = os.path.join(BUILD, "translations")
        if os.path.isdir(tdir):
            for fn in sorted(os.listdir(tdir)):
                if fn.endswith(".json"):
                    path = os.path.join(tdir, fn)
                    try:
                        data = json.load(open(path, encoding="utf-8"))
                    except Exception as exc:  # битый файл ребёнка
                        data = {}
                        print(f"WARN bad translation file {fn}: {exc}")
                    if isinstance(data, dict):
                        self.tr.update({k: repair(v) for k, v in data.items() if isinstance(v, str)})
                        self.tr_files.append((fn, len(data)))
        self.image_map = {}
        if load_images and os.path.exists(os.path.join(BUILD, "image_map.json")):
            self.image_map = json.load(open(os.path.join(BUILD, "image_map.json"), encoding="utf-8"))
        self.cov = Coverage()

    # ---------- перевод ----------
    def ru(self, sid, fallback_en=None):
        """Перевод по id сегмента; при отсутствии — оригинал (плюс запись в Coverage)."""
        if sid in self.tr:
            self.cov.used.add(sid)
            v = self.tr[sid]
            if v:                         # "" = перевод относился к другому тексту
                return clean_name(v) if sid.endswith(":name") else v
        text = fallback_en if fallback_en is not None else self.en.get(sid)
        if text is None:
            return ""
        self.cov.miss(sid)
        v = repair(text)
        return clean_name(v) if sid.endswith(":name") else v

    def field(self, kind, key, fld, en_text):
        """Перевод поля записи. Id сегмента используется только если он принадлежит тому
        же тексту: в игре служебные имена вроде Ability_AttributeBoost встречаются у
        нескольких способностей сразу, и слепой поиск по id отдаёт текст чужой способности.
        Дальше — поиск по совпадению текста, и только потом оригинал."""
        sid = f"{kind}:{key}:{fld}"
        want = norm(en_text)
        if not want:                       # пустого поля нет в корпусе — и пропуском не считаем
            v = self.tr.get(sid)
            return (clean_name(v) if sid.endswith(":name") else v) if v else ""
        own = self.en.get(sid)
        if own is not None:
            have = norm(own)
            if have == want or have.startswith(want) or want.startswith(have):
                return self.ru(sid, en_text)
        hit = self.by_norm.get(want)
        if hit:
            return self.ru(hit, en_text)
        if own is None and sid in self.tr:   # перевод добавлен вручную под id записи
            return self.ru(sid, en_text)
        self.cov.miss(sid)
        return repair(en_text)

    def ru_text(self, en_text, hint=None):
        """Перевод по тексту (для сегментов, собранных вне merge.py)."""
        sid = self.by_norm.get(norm(en_text)) or hint
        if sid:
            got = self.ru(sid, en_text)
            if got:
                return got
        return repair(en_text or "")

    def item_by_name(self, name_en):
        """Запись предмета по английскому имени (для названий компонентов и сборок)."""
        if not hasattr(self, "_by_name"):
            self._by_name = {repair(i.get("name_en") or "").lower(): i for i in self.items}
        return self._by_name.get(repair(str(name_en or "")).lower())

    def item_name_ru(self, name_en):
        it = self.item_by_name(name_en)
        if not it or not it.get("game_name"):
            return repair(name_en or "")
        return self.ru(f"item:{it['game_name']}:name", repair(it["name_en"]))

    def shop_cats(self, values):
        """Категории магазина: «damage armor» -> «урон · броня»."""
        out = []
        for v in values or []:
            for tok in repair(str(v)).lower().split():
                ru = LABEL_RU.get(tok) or self.local(tok)
                if ru and ru not in out:
                    out.append(ru)
        return out

    def tag(self, en_tag):
        """Метка категории: перевод сегмента tag:*, иначе словарь LABEL_RU."""
        return self.tr.get(f"tag:{en_tag}") or self.local(en_tag)

    def local(self, en_label):
        """Метки интерфейса/статов, которых нет в корпусе переводов."""
        en_label = repair(str(en_label or "")).strip()
        if en_label in LABEL_RU:
            return LABEL_RU[en_label]
        low = en_label.lower()
        for k, v in LABEL_RU.items():
            if k.lower() == low:
                return v
        return en_label

    def img(self, url, width=None, alt="", rel="../"):
        if not url:
            return ""
        local = self.image_map.get(url)
        src = (rel + local) if local else url
        attrs = f'src="{src}"'
        if alt:
            attrs += f' alt="{alt}"'
        attrs += ' loading="lazy"'
        if width:
            attrs += f' width="{width}"'
        return f"<img {attrs}>"

    def rel_img(self, url, width=None, alt=""):
        return self.img(url, width=width, alt=alt, rel="")

    @property
    def heroes(self):
        return self.entities["heroes"]

    @property
    def items(self):
        return self.entities["items"]

    @property
    def other_abilities(self):
        return self.entities["other_abilities"]

    def coverage_line(self):
        total = len(self.en)
        done = len([k for k in self.en if k in self.tr])
        return done, total


def esc_md(s):
    return repair(str(s or "")).replace("|", "\\|")


def md_paras(s):
    s = repair(str(s or "")).strip()
    parts = [p.strip() for p in re.split(r"\n+", s) if p.strip()]
    return "\n\n".join(parts) if parts else ""


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


def hero_by_name(corpus):
    out = {}
    for h in corpus.heroes:
        out[norm(h["name_en"])] = h["slug"]
    return out
