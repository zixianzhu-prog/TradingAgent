"""A shorter page for presenting: sections picked from the full Chinese page (dashboard/dist/top5.zh.html), grouped
in the order of the talk, with a left contents list of only those parts. The spoken words stay in their own file
(outputs/peter-meeting-script-zh.md); this page shows the evidence only. No names of the audience appear on it.

    python3 scripts/build_talk_page.py   -> dashboard/dist/talk.html

No model, no network: it cuts sections out of today's page, so the numbers are the page's.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import translate_page as tp  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "dashboard/dist/top5.zh.html"
OUTPUT = ROOT / "dashboard/dist/talk.html"
GROUPS = (
    ("一、新领域、新公司、融资", ("early", "commercial-chain", "lab", "ipo")),
    ("二、大药厂在用、动物实验到临床", ("deals", "smallcaps")),
    ("三、资金和内部人", ("funds",)),
    ("四、人的信号", ("people", "management-changes")),
    ("四之二、高管离任：按清单打分", ("departures",)),
    ("五、FDA 拒批", ("fda",)),
    ("六、价格和下单", ("board", "tickets", "under1b")),
    ("七、生物安全与疫情", ("biodefense",)),
    ("八、对标与跟踪记录", ("opinion-benchmark", "track")),
)
NEUTRAL = (("这是 Peter 要求的第一优先链条：", "这是第一优先的链条："), ("Peter 要的这条链：", "这条链："))


def section(page: str, sid: str) -> str:
    """The whole <section id=sid> element, nested sections included."""
    start = page.find(f'<section class="section" id="{sid}"')
    if start < 0:
        return ""
    depth = 0
    for m in re.finditer(r"<section\b|</section>", page[start:]):
        depth += 1 if m.group(0) == "<section" else -1
        if depth == 0:
            return page[start:start + m.end()]
    return page[start:]


def strip_toc(page: str) -> str:
    """Remove the full page's own contents list (scripts/translate_page.add_toc), so this page gets its own."""
    page = page.replace(tp.TOC_CSS, "").replace(tp.TOC_JS, "")
    return re.sub(r'<nav class="toc".*?</nav><button class="toc-btn" type="button">目录</button>', "", page, flags=re.S)


def build() -> str:
    page = strip_toc(SOURCE.read_text(encoding="utf-8"))
    start, end = page.find('<main class="page">'), page.rfind("</main>")
    prefix, suffix = page[:start], page[end + len("</main>"):]
    prefix = re.sub(r"<title>.*?</title>", "<title>AI 医疗研究代理精选</title>", prefix, count=1, flags=re.S)
    import json
    try:
        day = json.loads((ROOT / "state/order-tickets.json").read_text(encoding="utf-8"))["tickets"][0].get("priceDate")
    except (OSError, ValueError, KeyError, IndexError):
        day = None
    asof = re.match(r"(20\d\d-\d\d-\d\d)", day or "")
    body, nav = "", ""
    for g, (label, ids) in enumerate(GROUPS, 1):
        parts = [(sid, section(page, sid)) for sid in ids]
        parts = [(sid, s) for sid, s in parts if s]
        if not parts:
            continue
        gid = f"g{g}"
        items = ""
        for sid, s in parts:
            h = re.search(r'<h2 id="([^"]+)">(.*?)</h2>', s, re.S)
            if h:
                items += f'<li><a href="#{h.group(1)}">{re.sub(r"<[^>]+>", "", h.group(2)).strip()}</a></li>'
        nav += f'<li class="grp"><a href="#{gid}">{html.escape(label)}</a><ol>{items}</ol></li>'
        body += f'<h2 class="group-h" id="{gid}">{html.escape(label)}</h2>' + "".join(s for _, s in parts)
    for a, b in NEUTRAL:
        body = body.replace(a, b)
    intro = ('<header class="intro"><h1>AI 医疗研究代理 · 精选</h1>'
             f'<p>从完整页面里精选的部分，按讲解顺序排列{("；数据截至 " + asof.group(1)) if asof else ""}。'
             '所有单子都是纸面模拟，需要人工批准，不连接券商。</p></header>')
    toc = (f'<nav class="toc" aria-label="目录"><h2>目录</h2><input type="search" placeholder="搜索，例如：离任、FDA" aria-label="搜索小节">'
           f'<ol>{nav}</ol><a class="top" href="#">回到顶部</a></nav><button class="toc-btn" type="button">目录</button>')
    extra = ("<style>.toc li.grp>a{color:var(--ink);font-weight:700;margin-top:6px}.toc li.grp ol{margin:0 0 4px 10px}"
             "h2.group-h{font:700 clamp(24px,3vw,30px)/1.2 var(--serif);margin:48px 0 6px;padding-top:14px;border-top:3px solid var(--green)}</style>")
    return prefix + tp.TOC_CSS + extra + toc + '<main class="page">' + intro + body + "</main>" + suffix + tp.TOC_JS


def main() -> None:
    OUTPUT.write_text(build(), encoding="utf-8")
    print(str(OUTPUT))


if __name__ == "__main__":
    main()
