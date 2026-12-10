"""Генератор статического сайта: site/index.html + страницы героев и предметов.

Запуск:  python scripts/gen_site.py
Открывать: site/index.html (двойной клик, без сервера).
"""
import html
import json
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lib import DOCS, IMAGES, ROOT, SITE, Corpus, md_paras, norm, num, repair, write  # noqa: E402
from gen_docs import hero_md, item_md, title_ru  # noqa: E402
from md2html import md_to_html  # noqa: E402

STYLE = """/* Heroes of Newerth — справочник на русском */
:root{
  --bg:#0d1117; --bg2:#141a23; --card:#1a212c; --line:#2a3342; --tx:#dfe6f0; --tx2:#93a1b5;
  --accent:#c8a24a; --accent2:#4a90c8; --legion:#3f7fbf; --hell:#b6483f; --ok:#4bbf7a;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--tx);font:16px/1.6 "Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif}
a{color:var(--accent2);text-decoration:none}
a:hover{text-decoration:underline}
header.top{position:sticky;top:0;z-index:20;background:rgba(13,17,23,.94);backdrop-filter:blur(8px);
  border-bottom:1px solid var(--line);padding:10px 18px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
header.top .brand{font-weight:700;color:var(--accent);letter-spacing:.3px;white-space:nowrap}
header.top .brand span{color:var(--tx2);font-weight:400;font-size:13px;display:block;letter-spacing:0}
#q{flex:1;min-width:220px;max-width:520px;background:var(--bg2);border:1px solid var(--line);border-radius:22px;
  color:var(--tx);padding:9px 16px;outline:none}
#q:focus{border-color:var(--accent)}
.topnav{display:flex;gap:14px;font-size:14px;color:var(--tx2);align-items:center;flex-wrap:wrap}
.topnav b{color:var(--tx);font-weight:600}
main{max-width:1180px;margin:0 auto;padding:22px 18px 90px}
h1{font-size:30px;margin:.2em 0 .5em;color:#fff}
h2{font-size:23px;margin:1.5em 0 .5em;padding-bottom:.25em;border-bottom:1px solid var(--line);color:var(--accent)}
h3{font-size:19px;margin:1.4em 0 .4em;color:#fff}
h4{font-size:16px;margin:1.1em 0 .3em;color:var(--tx)}
p{margin:.55em 0}
ul{margin:.4em 0 .8em;padding-left:1.25em}
li{margin:.22em 0}
code{background:#0b0f16;border:1px solid var(--line);border-radius:4px;padding:1px 5px;font-size:.86em;color:#c6d3e6}
blockquote{margin:.8em 0;padding:10px 16px;background:var(--bg2);border-left:3px solid var(--accent);border-radius:0 8px 8px 0;color:var(--tx)}
table{border-collapse:collapse;margin:.7em 0;width:100%;max-width:720px;font-size:15px}
th,td{border:1px solid var(--line);padding:7px 11px;text-align:left;vertical-align:top}
th{background:var(--bg2);color:var(--tx2);font-weight:600}
tbody tr:nth-child(even){background:#151c26}
details{margin:.6em 0;border:1px solid var(--line);border-radius:8px;background:var(--bg2);padding:0 14px}
details>summary{cursor:pointer;padding:9px 0;color:var(--tx2);font-size:14px;user-select:none}
details[open]{padding-bottom:12px}
details[open]>summary{border-bottom:1px solid var(--line);margin-bottom:10px}
img{image-rendering:auto}
img[width]{background:#0b0f16;border-radius:10px;padding:4px}
hr{border:0;border-top:1px solid var(--line);margin:1.6em 0}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(184px,1fr));gap:14px;margin:18px 0 34px}
.card{display:flex;flex-direction:column;align-items:center;text-align:center;background:var(--card);
  border:1px solid var(--line);border-radius:12px;padding:12px 10px;transition:.15s;position:relative}
.card:hover{border-color:var(--accent);transform:translateY(-2px);text-decoration:none}
.card img{width:96px;height:96px;object-fit:contain;border-radius:8px;background:#0b0f16;padding:2px}
.card .ru{font-weight:600;color:#fff;margin-top:8px;line-height:1.25}
.card .en{font-size:12px;color:var(--tx2);margin-top:2px}
.card .tags{font-size:11px;color:var(--accent);margin-top:5px;line-height:1.3}
.card .cost{position:absolute;top:8px;right:9px;font-size:11px;color:var(--accent);background:#0b0f16;
  border:1px solid var(--line);border-radius:10px;padding:1px 7px}
.card.team-Hellbourne{border-left:3px solid var(--hell)}
.card.team-Legion{border-left:3px solid var(--legion)}
.count{color:var(--tx2);font-size:14px;margin-left:6px}
.meta{color:var(--tx2);font-size:13px;margin:.3em 0 1.2em}
.meta a{color:var(--tx2)}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px 26px;max-width:900px}
.back{font-size:14px;color:var(--tx2);margin-bottom:6px}
.empty{color:var(--tx2);font-style:italic;padding:20px}
kbd{background:#0b0f16;border:1px solid var(--line);border-bottom-width:2px;border-radius:4px;padding:1px 6px;font-size:12px}
.toggle{font-size:13px;color:var(--tx2);cursor:pointer;user-select:none;white-space:nowrap}
.toggle input{vertical-align:-2px}
footer{border-top:1px solid var(--line);margin-top:50px;padding:18px;color:var(--tx2);font-size:13px}
@media(max-width:640px){h1{font-size:24px}.cards{grid-template-columns:repeat(auto-fill,minmax(140px,1fr))}}
"""

APP = """(function(){
  var q=document.getElementById('q');
  var cards=[].slice.call(document.querySelectorAll('.card'));
  var shown0=cards.length;
  function filt(){
    var v=(q.value||'').trim().toLowerCase();
    if(!v){cards.forEach(function(e){e.classList.remove('hidden-by-search')});
      document.querySelectorAll('.section-cards').forEach(function(s){s.style.display=''});
      var n0=document.getElementById('shown'); if(n0)n0.textContent=shown0; return;}
    var shown=0;
    cards.forEach(function(c){
      var hit=(c.getAttribute('data-search')||'').indexOf(v)>=0;
      c.classList.toggle('hidden-by-search',!hit);
      if(hit)shown++;
    });
    document.querySelectorAll('.section-cards').forEach(function(s){
      var vis=[].slice.call(s.querySelectorAll('.card')).filter(function(c){return !c.classList.contains('hidden-by-search')}).length;
      s.style.display=vis?'':'none';
    });
    var n=document.getElementById('shown');if(n)n.textContent=shown;
  }
  if(q){q.addEventListener('input',filt);
    var m=location.hash.match(/[#&]q=([^&]+)/);if(m){q.value=decodeURIComponent(m[1]);filt();}
    if(document.getElementById('clear'))document.getElementById('clear').addEventListener('click',function(){q.value='';filt();q.focus();});}
  var tg=document.getElementById('showorig');
  if(tg){tg.addEventListener('change',function(){
    document.querySelectorAll('details').forEach(function(d){d.open=tg.checked;});});}
})();
"""


def page(title, body, depth, extra_class=""):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — Heroes of Newerth на русском</title>
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body class="{extra_class}">
<header class="top">
  <a class="brand" href="{up}index.html">HoN · Справочник<span>герои и предметы на русском</span></a>
  <input id="q" type="search" placeholder="Поиск по названию (рус. или англ.)" autocomplete="off">
  <label class="toggle"><input type="checkbox" id="showorig"> показать оригиналы</label>
  <nav class="topnav"><a href="{up}index.html">Каталог</a><a href="{up}heroes.html">Герои</a><a href="{up}items.html">Предметы</a><a href="{up}about.html">О данных</a><a href="https://github.com/tuxrider/hon-learnatorium-ru">GitHub</a></nav>
</header>
<main>
{body}
</main>
<script src="{up}assets/app.js"></script>
</body>
</html>
"""


def card(slug, ru, en, img, tags, cost="", team="", path=""):
    ds = norm(" ".join([ru, en, tags]))
    return (f'<a class="card team-{html.escape(team)}" href="{path}" data-search="{html.escape(ds, quote=True)}">'
            f'{f"<span class=cost>{html.escape(cost)}</span>" if cost else ""}'
            f'<img src="{img}" alt="{html.escape(en)}" loading="lazy">'
            f'<span class="ru">{html.escape(ru)}</span>'
            f'<span class="en">{html.escape(en)}</span>'
            f'<span class="tags">{html.escape(tags)}</span></a>')


def main():
    c = Corpus()
    os.makedirs(os.path.join(SITE, "assets"), exist_ok=True)
    write(os.path.join(SITE, "assets", "style.css"), STYLE)
    write(os.path.join(SITE, "assets", "app.js"), APP)

    heroes = c.heroes
    listed = [i for i in c.items if i.get("listed")]
    hidden = [i for i in c.items if not i.get("listed")]

    # ---------- страницы героев и предметов ----------
    for h in heroes:
        md = hero_md(c, h)
        body = md_to_html(md)
        ru = title_ru(c, "hero", h["slug"], h["name_en"])
        body = f'<p class="back"><a href="../index.html">Каталог</a> · <a href="../heroes.html">Герои</a> · {html.escape(h["name_en"])}</p>\n' + body
        write(os.path.join(SITE, "heroes", h["slug"] + ".html"), page(ru, body, 1))
    for it in listed:
        md = item_md(c, it)
        body = md_to_html(md)
        ru = title_ru(c, "item", it["game_name"] or it["slug"], it["name_en"], it.get("tier"))
        body = f'<p class="back"><a href="../index.html">Каталог</a> · <a href="../items.html">Предметы</a> · {html.escape(it["name_en"])}</p>\n' + body
        write(os.path.join(SITE, "items", it["slug"] + ".html"), page(ru, body, 1))

    # ---------- карточные каталоги ----------
    def hero_cards():
        out = []
        for h in sorted(heroes, key=lambda x: x["name_en"].lower()):
            ru = c.ru(f"hero:{h['slug']}:name", h["name_en"])
            roles = " · ".join(c.ru(f"role:{r}", r) for r in h.get("roles", []))
            img = f"../images/heroes/{h['item_id']}.webp" if h.get("item_id") else ""
            out.append(card(h["slug"], ru, h["name_en"], img, roles, "", h.get("team") or "", f"heroes/{h['slug']}.html"))
        return "\n".join(out)

    def item_cards():
        out = []
        for it in sorted(listed, key=lambda x: x["name_en"].lower()):
            ru = c.field("item", it["game_name"], "name", it["name_en"]) if it.get("game_name") else it["name_en"]
            en_i = it["name_en"] + (" " + it["tier"] if it.get("tier") else "")
            cats = " · ".join(c.local(x) for x in it.get("shop_categories") or [])
            if it.get("tier"):
                cats = (cats + " · " if cats else "") + "реликвия, ур. " + it["tier"]
            raw_c = it.get("cost") or 0
            price = (num(raw_c) if raw_c else "") or repair(it.get("cost_text") or "")
            cost = price + " з." if price.strip() else ""
            cats = cats or "вне магазина"
            img = f"../images/items/{it['item_id']}.webp" if it.get("item_id") else ""
            out.append(card(it["slug"], ru, en_i, img, cats, cost, "", f"items/{it['slug']}.html"))
        return "\n".join(out)

    done, total = c.coverage_line()
    write(os.path.join(SITE, "index.html"), page(
        "Каталог",
        f"""<h1>Heroes of Newerth — герои и предметы на русском</h1>
<p class="meta">Выгрузка из <a href="https://heroesofnewerth.com/ru/learnatorium/">Learnatorium</a>
от {date.today():%d.%m.%Y} · переведено сегментов: <b>{done}</b> из <b>{total}</b> ·
иконок сохранено: <b>{len(c.image_map)}</b> · <a href="about.html">как устроены данные</a></p>
<input id="q2" type="hidden">
<div class="section-cards"><h2>Герои <span class="count">{len(heroes)}</span></h2>
<div class="cards">{hero_cards()}</div></div>
<div class="section-cards"><h2>Предметы <span class="count">{len(listed)}</span></h2>
<div class="cards">{item_cards()}</div></div>
<p class="meta">Всего найдено сейчас: <b id="shown">{len(heroes) + len(listed)}</b>.
Поиск работает по русским и английским названиям; <kbd>Ctrl</kbd>+<kbd>F</kbd> по странице — тоже.</p>""", 0, extra_class="catalog"))

    write(os.path.join(SITE, "heroes.html"), page(
        "Герои", f'<p class="back"><a href="index.html">Каталог</a> · Герои</p><h1>Герои <span class="count">{len(heroes)}</span></h1>'
        f'<div class="section-cards"><div class="cards">{hero_cards()}</div></div>', 0, extra_class="catalog"))
    write(os.path.join(SITE, "items.html"), page(
        "Предметы", f'<p class="back"><a href="index.html">Каталог</a> · Предметы</p><h1>Предметы <span class="count">{len(listed)}</span></h1>'
        f'<div class="section-cards"><div class="cards">{item_cards()}</div></div>'
        + ('<h2>Служебные, без страницы в обучении</h2><ul>' + "".join(
            f"<li>{html.escape(c.ru(f'item:{i['game_name']}:name', i['name_en']) if i.get('game_name') else i['name_en'])} — {html.escape(i['name_en'])}</li>"
            for i in sorted(hidden, key=lambda x: x["name_en"].lower())) + "</ul>" if hidden else ""), 0, extra_class="catalog"))

    write(os.path.join(SITE, "about.html"), page(
        "О данных", f"""<p class="back"><a href="index.html">Каталог</a> · О данных</p>
<h1>Откуда эти тексты</h1>
<ul>
<li>Источник — официальный раздел обучения heroesofnewerth.com/ru/learnatorium: страницы героев и предметов,
а также файл игровых данных <code>gamedata-*.json</code> (числа, иконки, id).</li>
<li>Все {len(c.en)} текстовых сегментов (названия и описания героев, способностей, предметов, эффекты
списков покупки) переведены на русский по фиксированному словарю терминологии —
<code>GLOSSARY.md</code>. Перевод сделан для этого справочника; официальная локализация игры
может отличаться.</li>
<li>Оригинал каждой строки сохранён в сворачиваемом блоке «Оригинал (EN)»; включите «показать оригиналы» в шапке.</li>
<li>Числа соответствуют игре на дату выгрузки и меняются с патчами баланса.</li>
<li>Гайды-сборки игроков намеренно не включены: это мнения игроков, а не описание игры.</li>
</ul>
<h2>Где ещё лежат те же данные</h2>
<div class="grid2">
<p><b>Markdown</b><br><code>docs/README.md</code>, <code>docs/heroes/*.md</code>, <code>docs/items/*.md</code>,
<code>docs/abilities.md</code> — для чтения в редакторе и на GitHub.</p>
<p><b>JSON для агентов</b><br><code>docs/ai/README.md</code>, <code>docs/ai/heroes.json</code>,
<code>docs/ai/items.json</code>, <code>docs/ai/abilities_all.json</code>, <code>docs/ai/corpus.jsonl</code> —
структурированные записи и параллельный EN/RU корпус.</p>
<p><b>Картинки</b><br>Каталог <code>images/</code>: heroes, abilities, items, ui —
{len(c.image_map)} файлов WEBP/PNG, все подписаны прямо в страницах.</p>
<p><b>Всё это на GitHub</b><br>Репозиторий
<a href="https://github.com/tuxrider/hon-learnatorium-ru">github.com/tuxrider/hon-learnatorium-ru</a>:
код конвейера в <code>scripts/</code>, исходная выгрузка в <code>raw/</code> и <code>build/</code>,
переводы по сегментам в <code>build/translations/batch_01..15.json</code>
(плюс <code>manual.json</code> и перепривязка по тексту в <code>relink.json</code>),
словарь терминов <a href="https://github.com/tuxrider/hon-learnatorium-ru/blob/main/GLOSSARY.md">GLOSSARY.md</a>.
Файлы отдаются по прямым ссылкам вида
<code>/hon-learnatorium-ru/raw/gamedata.json</code> — удобно грузать агенту.</p>
<p><b>Пересобрать</b><br><code>python scripts/build_all.py</code> — весь конвейер из уже
скачанных данных (merge → привязка перевода → проверки → docs/ai/site);
<code>python scripts/build_all.py --fetch</code> — сначала заново скачать сайт.</p>
</div>""", 0))

    print(f"site: pages heroes={len(heroes)} items={len(listed)} index+3 служебные")


if __name__ == "__main__":
    main()
