"""Проверка переводов: полнота, JSON-валидность, сохранение чисел, отсутствие разметки и остатков EN.

Запуск:  python scripts/check_translations.py [--strict]
Отчёт:   build/check_report.txt
"""
import io
import json
import os
import re
import sys
import unicodedata
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
CYR = re.compile(r"[а-яёА-ЯЁ]")
LATIN_WORD = re.compile(r"[A-Za-z]{2,}")
NUMS = re.compile(r"\d+(?:[.,]\d+)?")
ALLOWED_LATIN = {
    "cd", "aoe", "dps", "hp", "mp", "pvp", "usa", "mmr", "dot", "id", "ok",
}
# служебные токены, которые намеренно остаются латиницей
CODEISH = re.compile(r"^(Ability_|Item_|Hero_|State_|[^ ]*\.material|.*\.vmod)$")


def norm(s):
    s = re.sub(r"\^[0-9a-z!*]{0,3}\^?", "", str(s or ""))
    s = s.replace("\r", " ").replace("\n", " ").replace("\xa0", " ")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip().lower()


def load_segments():
    with io.open(os.path.join(BUILD, "segments.json"), encoding="utf-8") as fh:
        return {r["id"]: r["text"] for r in json.load(fh)}


def check_value(sid, en, ru):
    problems = []
    if not isinstance(ru, str) or not ru.strip():
        problems.append("пусто")
        return problems
    if sid.endswith(":name") and len(ru.strip()) > 60:
        problems.append("слишком длинное название")
    if re.search(r"[{}]", ru):
        problems.append("фигурные скобки")
    if re.search(r"\^[0-9a-z!*]{1,3}\^", ru) or "^" in ru:
        problems.append("остаток разметки ^")
    for ln in ru.split("\n"):
        if "  " in ln or ln != ln.strip():
            problems.append("пробелы внутри строки")
            break
    if not CYR.search(ru) and not sid.endswith((":name",)):
        problems.append("нет кириллицы")
    if not CYR.search(ru) and sid.endswith(":name") and ru.strip().lower() == norm(en):
        problems.append("название не переведено")
    en_nums = Counter(NUMS.findall(en))
    ru_nums = Counter(NUMS.findall(ru))
    if en_nums != ru_nums:
        problems.append(f"числа: en={sorted(en_nums.items())} ru={sorted(ru_nums.items())}")
    latin = [w.group(0) for w in LATIN_WORD.finditer(ru)
             if w.group(0).lower() not in ALLOWED_LATIN and not CODEISH.match(w.group(0))]
    if len(latin) >= 3:
        problems.append("похоже, не переведено: " + " ".join(latin[:10]))
    return problems


def main():
    strict = "--strict" in sys.argv
    segs = load_segments()
    bdir = os.path.join(BUILD, "batches")
    tdir = os.path.join(BUILD, "translations")
    report = []
    stats = Counter()
    all_tr = {}
    for fn in sorted(os.listdir(bdir)):
        if not fn.startswith("batch_") or not fn.endswith(".json"):
            continue
        with io.open(os.path.join(bdir, fn), encoding="utf-8") as fh:
            batch = json.load(fh)
        tp = os.path.join(tdir, fn)
        report.append(f"\n=== {fn} (сегментов в пакете: {batch['count']})")
        if not os.path.exists(tp):
            report.append("  ФАЙЛ ПЕРЕВОДА ОТСУТСТВУЕТ")
            stats["missing_file"] += 1
            continue
        try:
            with io.open(tp, encoding="utf-8") as fh:
                data = json.load(fh)
        except Exception as exc:
            report.append(f"  НЕ ЧИТАЕТСЯ JSON: {exc}")
            stats["bad_json"] += 1
            continue
        ids = [s["id"] for s in batch["segments"]]
        extra = [k for k in data if k not in ids]
        absent = [k for k in ids if k not in data]
        stats["translated"] += len(data) - len(extra)
        if extra:
            report.append(f"  лишние ключи ({len(extra)}): {extra[:6]}")
        if absent:
            report.append(f"  нет переводов для {len(absent)} ключей: {absent[:6]}")
        stats["missing_keys"] += len(absent)
        bad = 0
        for k in ids:
            if k not in data:
                continue
            all_tr[k] = data[k]
            probs = check_value(k, segs.get(k, ""), data[k])
            if probs:
                bad += 1
                stats["flagged"] += 1
                report.append(f"  [{k}] " + " | ".join(probs))
                report.append(f"     EN: {segs.get(k, '')[:200]}")
                report.append(f"     RU: {str(data[k])[:200]}")
        report.append(f"  ключей: {len(data)}, проблемных строк: {bad}")
    with io.open(os.path.join(BUILD, "check_report.txt"), "w", encoding="utf-8") as fh:
        fh.write("СВОДКА: " + json.dumps(dict(stats), ensure_ascii=False) + "\n")
        fh.write(f"segmentов всего: {len(segs)}  переведено (по всем файлам): {len(all_tr)}\n")
        fh.write("\n".join(report))
    line = " | ".join(f"{k}={v}" for k, v in sorted(stats.items()))
    io.open(os.path.join(ROOT, ".probe", "last_check.txt"), "w", encoding="utf-8").write(
        line + "\n" + "\n".join(report[:400]) + "\n")
    print(line, f"segments={len(segs)} translated_unique={len(all_tr)}")
    if strict and (stats["bad_json"] or stats["missing_file"] or stats["missing_keys"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
