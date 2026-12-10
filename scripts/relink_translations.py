# -*- coding: utf-8 -*-
r"""Перепривязка переводов к новому корпусу сегментов.

Переводы хранятся под id сегмента. Если merge.py меняет состав, порядок или схему
id (новый сегмент, другой ключ), часть id перестаёт совпадать с ключами в
build/translations/batch_*.json — и страницы молча теряют перевод или, что хуже,
получают перевод чужого текста. Скрипт сопоставляет текущие сегменты со снапшотом
корпуса ПО ТЕКСТУ и пишет build/translations/relink.json: тот же перевод, но под
актуальным id.

relkink.json (результат скрипта) сам себе не источник: переводы берутся из batch_*.json,
manual.json и снимка предыдущего relink.json — поэтому пересчёт идемпотентен. в своём же пересчёте (пересчёт идемпотентен):
источник переводов — batch_*.json, manual.json и снапшот.

Запуск:  python scripts/relink_translations.py [снимок_старого_корпуса.json]
Снимок по умолчанию — build/segments_source.json (корпус, под который собраны
batch_*.json). Перед очередным прогоном merge.py стоит обновить снимок:
    copy build\segments.json build\segments_source.json
Отчёт:   build/relink_report.txt
"""
import glob
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lib import BUILD, norm, repair  # noqa: E402

TRANSL = os.path.join(BUILD, "translations")


def as_dict(seg):
    if isinstance(seg, list):
        return {s["id"]: s["text"] for s in seg}
    return dict(seg)


def load_base():
    """Переводы batch_*.json и manual.json; relink.json — выход этого скрипта.

    manual.json отдаёт перевод КОНКРЕТНОМУ id (текста, которого в прежнем снимке
    не было), поэтому по тексту он не распространяется: иначе ручная фраза
    «уезжает» на другую запись с тем же id в старом корпусе.
    """
    batch, manual = {}, {}
    for fn in sorted(glob.glob(os.path.join(TRANSL, "batch_*.json"))):
        batch.update({k: repair(v) for k, v in json.load(io.open(fn, encoding="utf-8")).items()
                      if isinstance(v, str)})
    if os.path.exists(os.path.join(TRANSL, "manual.json")):
        manual = {k: repair(v) for k, v in json.load(io.open(os.path.join(TRANSL, "manual.json"),
                                                             encoding="utf-8")).items()
                  if isinstance(v, str)}
    return batch, manual


def main(old_path):
    cur = as_dict(json.load(io.open(os.path.join(BUILD, "segments.json"), encoding="utf-8")))
    old = as_dict(json.load(io.open(old_path, encoding="utf-8")))
    batch, manual = load_base()
    base = dict(batch)
    base.update(manual)
    prev_path = os.path.join(TRANSL, "relink.json")
    prior = as_dict(json.load(io.open(prev_path, encoding="utf-8"))) if os.path.exists(prev_path) else {}
    # текст прежнего корпуса -> перевод (первым победил, как add() в merge.py)
    by_text = {}
    for sid, text in old.items():
        got = batch.get(sid) or prior.get(sid)
        if got and norm(text):
            by_text.setdefault(norm(text), got)


    relink, missing = {}, []
    for sid, text in cur.items():
        want = by_text.get(norm(text))
        if want is None and sid in old and norm(old[sid]) == norm(text):
            want = base.get(sid)
        if want is None:
            # под прежним id был перевод другого текста -> прямо помечаем «перевода нет»,
            # иначе batch_*.json продолжит подставлять чужую фразу
            if sid in base and sid not in manual:
                relink[sid] = ""
            if sid not in manual:
                missing.append((sid, text))
            continue
        if base.get(sid) != want:
            relink[sid] = want

    io.open(os.path.join(TRANSL, "relink.json"), "w", encoding="utf-8", newline="\n").write(
        json.dumps(relink, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    have = len([k for k in cur if k in base or k in relink])
    rep = [
        f"снапшот: {old_path} ({len(old)} сегментов)",
        f"текущий корпус: {len(cur)} сегментов",
        f"перевод есть (batch/manual/relink): {have}",
        f"перелинковано или исправлено по тексту: {len(relink)}",
        f"осталось без перевода: {len(missing)}",
    ]
    for sid, text in missing:
        rep.append(f"  {sid} :: {text[:130]}")
    io.open(os.path.join(BUILD, "relink_report.txt"), "w", encoding="utf-8", newline="\n").write(
        "\n".join(rep) + "\n")
    print("\n".join(rep))
    return missing


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1
         else os.path.join(BUILD, "segments_source.json"))
