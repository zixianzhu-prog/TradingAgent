"""Chinese copy of the demo page from a phrase table.

The English page stays the source of truth. This script walks every text node of the
rendered HTML, replaces each number with {n} to form a lookup key, and substitutes the
Chinese phrase from trend-agent/i18n/top5.zh.json, putting the numbers back in order.
Text with no entry stays in English: news headlines, quotes from filings (they must
match the source word for word), company and applicant names.

    python3 scripts/translate_page.py                      # writes dashboard/dist/top5.zh.html
    python3 scripts/translate_page.py --missing out.json   # also lists untranslated phrases
"""
from __future__ import annotations

import argparse
import html as htmllib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NUMBER = re.compile(r"\d+(?:[.,]\d+)*")
TOKEN = re.compile(r"(<[^>]+>)")
SKIP_OPEN = re.compile(r"<(style|script)\b", re.I)
SKIP_CLOSE = re.compile(r"</(style|script)>", re.I)


def key_of(text: str) -> tuple[str, list[str]]:
    return NUMBER.sub("{n}", text), NUMBER.findall(text)


INDEXED = re.compile(r"\{n:(\d+)\}")


def fill(template: str, numbers: list[str]) -> str:
    # {n:K} (1-based) lets a translation put the numbers in a different order than the English sentence.
    if INDEXED.search(template):
        wanted = [int(k) for k in INDEXED.findall(template)]
        if sorted(wanted) != list(range(1, len(numbers) + 1)):
            return ""
        return INDEXED.sub(lambda m: numbers[int(m.group(1)) - 1], template)
    parts = template.split("{n}")
    if len(parts) - 1 != len(numbers):
        return ""
    return "".join(p + (numbers[i] if i < len(numbers) else "") for i, p in enumerate(parts))


SPLITS = ((". ", "。"), ("; ", "；"), (", ", "、"))


def piecewise(text: str, table: dict[str, str], depth: int = 0) -> str:
    """The whole text if the table has it; otherwise split on sentences, then "; ", then ", " and translate each part,
    keeping the result only when every part is in the table (a half-translated line is worse than English)."""
    key, numbers = key_of(text)
    if key in table:
        return fill(table[key], numbers)
    if depth >= len(SPLITS):
        return ""
    sep, joiner = SPLITS[depth]
    if sep in text:
        parts = [piecewise(part.strip().rstrip("."), table, depth + 1) for part in text.split(sep) if part.strip()]
        return joiner.join(parts) + ("。" if joiner == "。" else "") if parts and all(parts) else ""
    return piecewise(text, table, depth + 1)


def translate(html: str, table: dict[str, str]) -> tuple[str, set[str]]:
    out, missing, skipping, anchor = [], set(), False, 0
    for piece in TOKEN.split(html):
        if piece.startswith("<"):
            if re.match(r"<a\b", piece, re.I):
                anchor += 1
            elif re.match(r"</a>", piece, re.I):
                anchor = max(0, anchor - 1)
            if SKIP_OPEN.match(piece):
                skipping = True
            elif SKIP_CLOSE.match(piece):
                skipping = False
            out.append(piece)
            continue
        text = piece.strip()
        if skipping or not text or not re.search(r"[A-Za-z]{2}", text):
            out.append(piece)
            continue
        key, numbers = key_of(htmllib.unescape(text))
        chinese = piecewise(htmllib.unescape(text), table)
        if chinese:
            lead, trail = piece[:len(piece) - len(piece.lstrip())], piece[len(piece.rstrip()):]
            out.append(lead + htmllib.escape(chinese, quote=False) + trail)
        else:
            missing.add(("link: " if anchor else "") + key)
            out.append(piece)
    return "".join(out), missing


TOC_CSS = """
<style>
/* Left table of contents for the Chinese page: fixed on wide screens, a drawer behind a button on narrow ones. */
.toc{position:fixed;top:0;left:0;bottom:0;width:232px;padding:calc(18px + env(safe-area-inset-top,0px)) 14px 18px calc(16px + env(safe-area-inset-left,0px));
  overflow-y:auto;background:var(--card);border-right:1px solid var(--line);z-index:40;font:14px/1.45 var(--sans);box-sizing:border-box}
.toc h2{font:600 15px/1.3 var(--sans);margin:0 0 10px;color:var(--ink)}
.toc input{width:100%;box-sizing:border-box;padding:6px 8px;margin:0 0 10px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);font:inherit}
.toc ol{list-style:none;margin:0;padding:0}
.toc li a{display:block;padding:5px 8px;border-radius:6px;color:var(--muted);text-decoration:none;border-left:3px solid transparent}
.toc li a:hover{background:var(--green-soft);color:var(--ink)}
.toc li a.on{color:var(--green);border-left-color:var(--green);background:var(--green-soft);font-weight:600}
.toc .top{display:block;margin-top:12px;font-size:13px;color:var(--muted)}
.toc-btn{display:none;position:fixed;left:calc(14px + env(safe-area-inset-left,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:41;
  padding:9px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 14px var(--sans);box-shadow:0 2px 10px rgba(0,0,0,.15);cursor:pointer}
@media (min-width:1500px){main.page{margin-left:max(252px,calc((100vw - 1040px)/2))}}
@media (max-width:1499px){.toc{transform:translateX(-105%);transition:transform .2s;box-shadow:2px 0 16px rgba(0,0,0,.18)}.toc.open{transform:none}.toc-btn{display:block}}
html{scroll-padding-top:12px}
</style>
"""

TOC_JS = """
<script>
{
  const nav = document.querySelector('.toc'), btn = document.querySelector('.toc-btn'), box = nav.querySelector('input');
  const links = [...nav.querySelectorAll('ol a')];
  btn.addEventListener('click', () => nav.classList.toggle('open'));
  links.forEach(a => a.addEventListener('click', () => { if (innerWidth < 1500) nav.classList.remove('open'); }));
  box.addEventListener('input', () => { const q = box.value.trim().toLowerCase();
    links.forEach(a => a.parentElement.hidden = q && !a.textContent.toLowerCase().includes(q)); });
  const heads = links.map(a => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
  const mark = () => { let cur = heads[0];
    for (const h of heads) if (h.getBoundingClientRect().top < 120) cur = h;
    links.forEach(a => a.classList.toggle('on', cur && a.getAttribute('href') === '#' + cur.id)); };
  addEventListener('scroll', mark, {passive: true}); mark();
}
</script>
"""


def add_toc(page: str) -> str:
    """A left table of contents built from the page's own section headings (h2 with an id), in page order."""
    items = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', page, re.S)
    if not items:
        return page
    lis = "".join(f'<li><a href="#{hid}">{re.sub(r"<[^>]+>", "", text).strip()}</a></li>' for hid, text in items)
    nav = (f'<nav class="toc" aria-label="目录"><h2>目录</h2><input type="search" placeholder="搜索小节，例如：离任、FDA" aria-label="搜索小节">'
           f'<ol>{lis}</ol><a class="top" href="#">回到顶部</a></nav><button class="toc-btn" type="button">目录</button>')
    # Right before the main column: the file has no <head>/<body> of its own (the publisher wraps it), and the
    # <title> and page styles at the top must stay first.
    anchor = '<main class="page">'
    page = page.replace(anchor, TOC_CSS + nav + anchor, 1) if anchor in page else page + TOC_CSS + nav
    return page + TOC_JS


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the Chinese copy of the demo page")
    parser.add_argument("--source", default=str(ROOT / "dashboard/dist/top5.html"))
    parser.add_argument("--table", default=str(ROOT / "trend-agent/i18n/top5.zh.json"))
    parser.add_argument("--output", default=str(ROOT / "dashboard/dist/top5.zh.html"))
    parser.add_argument("--missing")
    args = parser.parse_args()
    table = json.loads(Path(args.table).read_text(encoding="utf-8"))
    html, missing = translate(Path(args.source).read_text(encoding="utf-8"), table)
    html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta http-equiv="content-language" content="zh-CN">', 1)
    note = ('<p class="note" style="margin:0">中文版：由英文页按对照表自动生成，每天随英文页更新。'
            '文件原文引用、新闻标题、公司名和股票代码保留英文，便于与来源核对。</p>')
    html = html.replace('<header class="intro">', '<header class="intro">\n    ' + note, 1)
    html = add_toc(html)
    Path(args.output).write_text(html, encoding="utf-8")
    if args.missing:
        Path(args.missing).write_text(json.dumps(sorted(missing), ensure_ascii=False, indent=0), encoding="utf-8")
    print(json.dumps({"output": args.output, "untranslated": len(missing)}))


if __name__ == "__main__":
    main()
