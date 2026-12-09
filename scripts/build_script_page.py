"""The spoken script as a private reading page (phone friendly), separate from the curated page that is shown.

    python3 scripts/build_script_page.py   -> dashboard/dist/script.html

Source: outputs/peter-meeting-script-zh.md. No model, no network.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "outputs/peter-meeting-script-zh.md"
OUTPUT = ROOT / "dashboard/dist/script.html"

CSS = """
/* VOICE work: a script read while speaking
   IDEA a speaker's cue cards: big readable text, one part after another, times in the margin
   PICTURE none beyond the text: the contents strip is the only navigation
   COLOUR white ground, navy ink, one magenta accent for the key parts
   TYPE Noto Sans SC throughout
   LAYOUT one reading column, contents strip on top; same on phone */
:root{--bg:#ffffff;--ink:#0b1f4b;--muted:#4d5d82;--line:#dfe5f2;--panel:#f4f6fb;--accent:#e0115f}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#070f26;--ink:#e9eefb;--muted:#9fb0d6;--line:#1e2c55;--panel:#0c1838;--accent:#ff4d8d}}
:root[data-theme="dark"]{--bg:#070f26;--ink:#e9eefb;--muted:#9fb0d6;--line:#1e2c55;--panel:#0c1838;--accent:#ff4d8d}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.75 "Noto Sans SC",system-ui,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:24px max(5vw,16px,env(safe-area-inset-right,0px)) 80px max(5vw,16px,env(safe-area-inset-left,0px))}
h1{font:700 28px/1.25 "Noto Sans SC",sans-serif;margin:0 0 8px}
.note{font-size:15px;color:var(--muted);margin:4px 0}
nav{display:flex;flex-wrap:wrap;gap:6px;margin:16px 0 8px}
nav a{font-size:14px;padding:4px 10px;border:1px solid var(--line);border-radius:999px;color:var(--ink);text-decoration:none;background:var(--panel)}
nav a.key{border-color:var(--accent);color:var(--accent)}
section{border-top:1px solid var(--line);padding:22px 0 8px}
h2{font:700 22px/1.3 "Noto Sans SC",sans-serif;margin:0 0 10px;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
h2 small{font-size:14px;font-weight:500;color:var(--muted)}
h2 .key{font-size:12px;color:var(--accent);border:1px solid var(--accent);border-radius:4px;padding:0 5px}
p{margin:0 0 14px}
.q{border-left:3px solid var(--line);padding-left:12px;margin:0 0 14px}
.q b{display:block}
"""


def inline(text: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(text))


def build() -> str:
    title, notes, parts, cur = "口语稿", [], [], None
    for line in SOURCE.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            cur = {"title": line[3:].strip(), "lines": []}
            parts.append(cur)
        elif line.strip() == "---":
            continue
        elif cur is None and line.startswith("> "):
            notes.append(line[2:].strip())
        elif cur is not None and line.strip():
            cur["lines"].append(line.strip())
    nav, body = "", ""
    for i, p in enumerate(parts, 1):
        m = re.match(r"(.+?)（(.+?)）$", p["title"])
        name, timing = (m.group(1), m.group(2)) if m else (p["title"], "")
        key = "重点" in timing
        timing = timing.replace("，重点", "").replace("重点", "").strip("，")
        nav += f'<a href="#s{i}" class="{"key" if key else ""}">{html.escape(name)}</a>'
        text = ""
        for line in p["lines"]:
            q = re.match(r"- \*\*(.+?)\*\*\s*(.*)", line)
            text += f'<div class="q"><b>{html.escape(q.group(1))}</b>{inline(q.group(2))}</div>' if q else f"<p>{inline(line.lstrip('- '))}</p>"
        body += (f'<section id="s{i}"><h2>{html.escape(name)}<small>{html.escape(timing)}</small>'
                 f'{"<span class=key>重点</span>" if key else ""}</h2>{text}</section>')
    return (f"<title>口语稿</title>\n<meta name=\"claude:viewport-fit-sides\" content=\"cover\">\n"
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700&display=swap">\n'
            f"<style>{CSS}</style>\n<div class=\"wrap\"><h1>{html.escape(title)}</h1>"
            + "".join(f'<p class="note">{inline(n)}</p>' for n in notes)
            + f"<nav>{nav}</nav>{body}</div>")


def main() -> None:
    OUTPUT.write_text(build(), encoding="utf-8")
    print(str(OUTPUT))


if __name__ == "__main__":
    main()
