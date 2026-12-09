"""Шаг 5. Разбивает корпус сегментов на пакеты для параллельного перевода.

Пакеты группируются по сущностям (герой целиком, предмет целиком), чтобы
переводчик держал контекст в одном потоке.

Результат: build/batches/batch_NN.json  = {"target_chars":N,"segments":[{"id","en"}]}
           build/batches/MANIFEST.json  = список пакетов с составом
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import BUILD  # noqa: E402

BATCH_CHARS = int(sys.argv[1]) if len(sys.argv) > 1 else 18000

segs = json.loads((BUILD / "segments.json").read_text(encoding="utf-8"))
ent = json.loads((BUILD / "entities.json").read_text(encoding="utf-8"))

# ability -> hero, item slug -> item key
ability_hero = {}
for h in ent["heroes"]:
    for a in h["abilities"]:
        ability_hero[a["game_name"] or a["name_en"]] = h["slug"]


def group_of(sid: str) -> str:
    if sid.startswith("hero:"):
        return "hero:" + sid.split(":")[1]
    if sid.startswith("ability:"):
        key = sid.split(":")[1]
        return "hero:" + ability_hero[key] if key in ability_hero else "ability:" + key
    if sid.startswith(("item:", "itemtip:")):
        return "item:" + sid.split(":")[1]
    return "misc"


groups: dict[str, list[dict]] = {}
for s in segs:
    groups.setdefault(group_of(s["id"]), []).append(s)

gsize = {g: sum(len(x["text"]) for x in v) for g, v in groups.items()}
order = sorted(groups, key=lambda g: (-gsize[g], g))
big = [(g, gsize[g]) for g in order if gsize[g] > BATCH_CHARS]
print(f"групп: {len(groups)}, сегментов: {len(segs)}, символов: {sum(gsize.values())}")
print("группы больше лимита (будут разрезаны):", [b[0] for b in big][:6])

batches: list[list[dict]] = []
cur: list[dict] = []
cur_n = 0


def put(items: list[dict]) -> None:
    global cur, cur_n
    for s in items:
        n = len(s["text"])
        if cur and cur_n + n > BATCH_CHARS:
            batches.append(cur)
            cur, cur_n = [], 0
        cur.append(s)
        cur_n += n
    if cur_n >= BATCH_CHARS:
        batches.append(cur)
        cur, cur_n = [], 0


for g in order:
    put(groups[g])
if cur:
    batches.append(cur)

outdir = BUILD / "batches"
outdir.mkdir(parents=True, exist_ok=True)
for old in outdir.glob("batch_*.json"):
    old.unlink()

manifest = []
for i, b in enumerate(batches, 1):
    payload = {
        "batch": i,
        "segments": [{"id": s["id"], "en": s["text"]} for s in b],
        "count": len(b),
        "chars": sum(len(s["text"]) for s in b),
    }
    (outdir / f"batch_{i:02d}.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    manifest.append({"batch": i, "count": len(b), "chars": payload["chars"],
                     "kinds": sorted({s["id"].split(":")[0] for s in b}),
                     "heroes": sorted({s["id"].split(":")[1] for s in b if s["id"].startswith(("hero:", "ability:"))})[:40]})

(outdir / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"пакетов: {len(batches)}")
for m in manifest:
    print(f"  batch_{m['batch']:02d}: {m['count']:4d} сегм., {m['chars']:6d} симв.  {','.join(m['kinds'])}")
