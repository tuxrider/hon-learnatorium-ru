"""Раскрытие внутриигровой разметки строк HoN в нормальный текст.

Правила (выведены из raw/gamedata.json и сверены с отрисованным HTML сайта):
  ^o ^g ^r ^c ^y ^b ^m ^t ^p ^!i ^!  — цветовые/стилевые префиксы (1-2 символа)
  ^123                                — цвет из числовой палитры (ровно 3 цифры)
  ^*                                  — конец выделенного участка
  {a,b,c}                             — значения по уровням -> "a / b / c"
  \\n                                  — перевод строки
"""
from __future__ import annotations

import re

OPEN_MARKUP = re.compile(r"\^(?:\*|[0-9]{3}|[a-z]|![a-z]?)")
CLOSE_MARKUP = re.compile(r"\^\*")
BRACES = re.compile(r"\{([^{}]+)\}")


def expand(s: str, keep_marks: bool = False) -> str:
    if not s:
        return ""
    t = s.replace("\\r\\n", "\n").replace("\\n", "\n")
    if keep_marks:
        t = t.replace("^*", "[/]").strip()
        return BRACES.sub(lambda m: " / ".join(x.strip() for x in m.group(1).split(",")), t)
    t = CLOSE_MARKUP.sub("", t)
    t = OPEN_MARKUP.sub("", t)
    t = BRACES.sub(lambda m: " / ".join(x.strip() for x in m.group(1).split(",")), t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r" *\n *", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def norm(s: str) -> str:
    """Нормализация для сравнения: регистр, пунктуация-разделители, пробелы."""
    s = expand(s).lower()
    s = s.replace("\u00a0", " ").replace("\u2019", "'").replace("\u2013", "-")
    s = re.sub(r"\s*/\s*", " / ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()
