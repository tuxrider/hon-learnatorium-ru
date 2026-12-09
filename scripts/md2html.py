"""Миниатюрный конвертер Markdown → HTML для статического сайта.

Поддерживает ровно те конструкции, которые генерирует gen_docs.py:
заголовки, таблицы, списки, жирный/курсив/код, ссылки, <img>/<details>/<a> как есть.
"""
import re

RAW_OK = re.compile(r"^\s*</?(details|summary|div|section|aside|img|a|br|hr|p|span)\b", re.I)
BLOCK_TAGS = re.compile(r"^\s*</?(details|summary|div|section|aside)\b", re.I)


def inline(s):
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"(?<!href=\")(https?://[^\s<>\"]+)(?=[\s<]|$)", r'<a href="\1">\1</a>', s)
    return s


def md_to_html(md):
    out = []
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if not st:
            i += 1
            continue
        if BLOCK_TAGS.match(st):
            out.append(st)
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", st)
        if m:
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if re.match(r"^(---+|\*\*\*+)\s*$", st):
            out.append("<hr>")
            i += 1
            continue
        if st.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote><p>{inline(' '.join(buf))}</p></blockquote>")
            continue
        if st.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            if rows:
                head = rows[0]
                body = [r for r in rows[1:] if not re.match(r"^[\s:|-]+$", "|".join(r))]
                t = ["<table>", "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>", "<tbody>"]
                for r in body:
                    t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
                t += ["</tbody>", "</table>"]
                out.append("\n".join(t))
            continue
        if re.match(r"^[-*]\s+", st):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]).strip())
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\d+\.\s+", st):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip())
                i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>")
            continue
        # абзац: собираем строки до пустой или структурной
        buf = [st]
        i += 1
        while i < len(lines) and lines[i].strip() and not BLOCK_TAGS.match(lines[i].strip()) \
                and not re.match(r"^(#{1,6}\s|>|\||[-*]\s|\d+\.\s|---)", lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)
