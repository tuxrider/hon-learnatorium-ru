"""Пересборка справочникаHeroes of Newerth одной командой.

    python scripts/build_all.py            # только пересобрать docs/ ai/ site/ из уже скачанных данных
    python scripts/build_all.py --fetch    # заново скачать страницы, картинки и игровые данные

Порядок шагов (полный цикл):
    fetch_master.py   -> raw/gamedata.json, raw/master.json
    fetch_pages.py    -> raw/hero_pages.json, raw/item_pages.json
    expand.py         -> raw/strings_expanded.json (подстановка <InvalidSprite> и т.п.)
    fetch_images.py   -> images/** + build/image_map.json
    merge.py          -> build/entities.json, build/segments.json
    relink_translations.py -> build/translations/relink.json (переводы привязываются
                       к новым id по ТЕКСТУ сегмента; нужно после каждого merge,
                       потому что служебные имена в игре повторяются)
    translate.workflow.js (субагенты) -> build/translations/batch_NN.json
    check_translations.py -> build/check_report.txt
    audit_fields.py   -> проверка, что перевод поля относится к тексту этой же
                       записи (ловит подмену чужой способности)
    gen_docs.py       -> docs/**  (markdown для человека)
    gen_ai.py         -> docs/ai/** (json для ИИ-агентов)
    gen_site.py       -> site/**   (статический сайт)
"""

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Windows-консоль по умолчанию cp866 и ломает кириллицу в логах шагов.
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FETCH_STEPS = [
    ("fetch_master.py", "игровые данные + список страниц"),
    ("fetch_pages.py", "страницы героев и предметов"),
    ("expand.py", "раскрытие шаблонов строк"),
    ("fetch_images.py", "иконки и портреты"),
]
BUILD_STEPS = [
    ("merge.py", "сборка сущностей и сегментов"),
    ("relink_translations.py", "привязка переводов к актуальным id"),
    ("make_batches.py", "пакеты для перевода"),
    ("check_translations.py", "проверка переводов"),
    ("audit_fields.py", "перевод <-> текст каждой записи"),
    ("gen_docs.py", "markdown для человека"),
    ("gen_ai.py", "json для агентов"),
    ("gen_site.py", "статический сайт"),
]


def run(script, note):
    path = os.path.join(HERE, script)
    print(f"  -> {script:<24} {note}", flush=True)
    r = subprocess.run([sys.executable, path], cwd=HERE)
    if r.returncode != 0:
        sys.exit(f"!! {script} завершился с кодом {r.returncode}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true",
                    help="заново скачать всё с heroesofnewerth.com (нужен интернет)")
    args = ap.parse_args()

    if args.fetch:
        print("[1/3] скачивание с сайта")
        for s, n in FETCH_STEPS:
            run(s, n)
    print("[2/3] сборка данных")
    for s, n in BUILD_STEPS[:5]:
        run(s, n)
    print("[3/3] генерация вывода")
    for s, n in BUILD_STEPS[5:]:
        run(s, n)

    root = os.path.dirname(HERE)
    counts = {
        "docs/heroes": len(os.listdir(os.path.join(root, "docs", "heroes"))),
        "docs/items": len(os.listdir(os.path.join(root, "docs", "items"))),
        "site": sum(len(f) for _, _, f in os.walk(os.path.join(root, "site"))),
        "images": sum(len(f) for _, _, f in os.walk(os.path.join(root, "images"))),
    }
    print("\nготово:", ", ".join(f"{k}={v}" for k, v in counts.items()))
    print("читать:  docs/README.md   сайт: site/index.html   для агентов: docs/ai/README.md")


if __name__ == "__main__":
    main()
