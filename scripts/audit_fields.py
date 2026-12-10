# -*- coding: utf-8 -*-
"""Аудит: перевод поля записи соответствует ТЕКСТУ этой записи.

Проверяет то, что не ловит покрытие: ситуацию, когда под id сегмента лежит чужая
способность (в игре служебные имена вроде Ability_AttributeBoost встречаются у
нескольких способностей). Для каждой записи берём перевод так же, как генераторы
(Corpus.field), и сравниваем с переводом сегмента, у которого тот же текст.

Запуск: python scripts/audit_fields.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lib import Corpus, norm, repair  # noqa: E402


def check(c, kind, key, fld, en_text, where):
    if not (en_text or "").strip():
        return None
    got = c.field(kind, key, fld, en_text)
    sid = c.by_norm.get(norm(en_text))
    want = c.tr.get(sid) if sid else None
    if want is None:                      # сегмента с таким текстом нет — ожидаем оригинал
        want = repair(en_text)
    if fld.endswith(":name") or fld == "name":
        from build_lib import clean_name
        got, want = clean_name(got or ""), clean_name(want or "")
    return None if (got or "").strip() == (want or "").strip() else (where, got, want)


def main():
    c = Corpus()
    bad, checked = [], 0
    for h in c.heroes:
        for a in h.get("abilities", []):
            key = a.get("game_name") or a.get("name_en")
            for fld, val in (("name", a.get("name_en")), ("desc", a.get("description_en"))):
                checked += 1
                r = check(c, "ability", key, fld, val or "", f"герой {h['name_en']} / {key} / {fld}")
                if r:
                    bad.append(r)
    for it in c.items:
        key = it.get("game_name") or it.get("name_en")
        for fld, val in (("name", it.get("name_en")), ("desc", it.get("description_en"))):
            checked += 1
            r = check(c, "item", key, fld, val or "", f"предмет {it['name_en']} / {fld}")
            if r:
                bad.append(r)
    for a in c.other_abilities:
        key = a.get("game_name") or a.get("name_en")
        for fld, val in (("name", a.get("name_en")), ("desc", a.get("description_en"))):
            checked += 1
            r = check(c, "ability", key, fld, val or "", f"прочее / {key} / {fld}")
            if r:
                bad.append(r)
    print(f"проверено полей: {checked} | несовпадений перевод↔текст: {len(bad)}")
    for where, got, want in bad[:40]:
        print(f"  {where}\n    как в документе: {got[:90]!r}\n    по тексту:        {want[:90]!r}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
