"""The talk page: the left contents list is only the parts of the spoken script, and each part
shows the words to say next to the evidence to put on screen, built from today's data.

    python3 scripts/build_talk_page.py   -> dashboard/dist/talk.html

Text comes from outputs/peter-meeting-script-zh.md (headings "## ..."); tables reuse scripts/build_peter_brief.py so the
numbers match the brief. No model, no network.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_peter_brief as bp  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "outputs/peter-meeting-script-zh.md"
OUTPUT = ROOT / "dashboard/dist/talk.html"
ACTION = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待", "avoid": "回避"}


def esc(v) -> str:
    return html.escape(str(v), quote=True)


def clean(text: str) -> str:
    """No names or meeting framing on the page: it may be shown on screen as is."""
    text = text.replace("Peter，", "").replace("Peter 可能追问", "可能被问到的问题").replace("给 Peter 看", "给对方看")
    text = re.sub(r"\s*Peter\s*", "", text)
    return text


def inline(text: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(text))


def sections(md: str) -> tuple[list[str], list[dict]]:
    """Notes above the first heading, then each '## ' part with its paragraphs and bullet items."""
    head, parts, cur = [], [], None
    for line in md.splitlines():
        line = clean(line)
        if line.startswith("## "):
            cur = {"title": line[3:].strip(), "paras": [], "bullets": []}
            parts.append(cur)
        elif line.startswith("# ") or line.strip() == "---":
            continue
        elif cur is None:
            if line.startswith("> "):
                head.append(line[2:].strip())
        elif line.startswith("- "):
            cur["bullets"].append(line[2:].strip())
        elif line.strip():
            cur["paras"].append(line.strip())
    return head, parts


def table(head: list[str], rows: str) -> str:
    return (f'<div class="scroll"><table><thead><tr>{"".join(f"<th>{esc(h)}</th>" for h in head)}</tr></thead>'
            f"<tbody>{rows}</tbody></table></div>")


def ledger_rows(prefixes: tuple[str, ...]) -> str:
    out = ""
    for t in bp.load("state/backtest-ledger.json", {}).get("tests", []):
        if t["name"].startswith(prefixes):
            verdict = "站得住" if t.get("survives") else ("名义显著，校正后不算" if t.get("p") is not None and t["p"] < 0.05 else "不显著")
            cls = "yes" if t.get("survives") else "no"
            out += f'<tr><td>{esc(t["name"])}</td><td>{esc(t["detail"])}</td><td class="{cls}">{verdict}</td></tr>'
    return out


def tickets_rows() -> str:
    tickets = bp.load("state/order-tickets.json", {}).get("tickets", [])
    order = {"buy": 0, "starter": 1, "wait": 2}
    rows = ""
    for t in sorted((x for x in tickets if x["action"] in ("buy", "starter") or x.get("chaseWarning")), key=lambda x: order.get(x["action"], 3)):
        note = []
        if t.get("price") and t.get("safetyFloor") and t["price"] < t["safetyFloor"]:
            note.append("跌破安全底线")
        if t.get("chaseWarning"):
            note.append(f"追涨提醒：上调指引后 20 日相对 XBI {t['chaseWarning']['move20']:+.0%}")
        size = f"{t['positionPct']:.1%}" if t.get("positionPct") else "—"
        rows += (f'<tr><td><b>{esc(t["ticker"])}</b></td><td class="a-{t["action"]}">{ACTION.get(t["action"], t["action"])} {size}</td>'
                 f'<td>${t["price"]:.2f}</td><td>${t["limitPrice"]:.2f}</td><td>${(t.get("safetyFloor") or 0):.2f}</td><td>{esc("；".join(note) or "—")}</td></tr>')
    return rows


def mgmt_rows(limit: int = 6) -> str:
    kind = {"leave": "离任", "join": "新任", "unknown": "人事变动"}
    rows = ""
    for e in bp.load("state/management-changes.json", {}).get("events", [])[:limit]:
        rows += (f'<tr><td>{esc(e["date"])}</td><td><b>{esc(e["ticker"])}</b></td><td>{kind.get(e["kind"], e["kind"])}</td>'
                 f'<td><a href="{esc(e["url"])}" target="_blank" rel="noopener">{esc(e["quote"][:110])}</a></td></tr>')
    return rows


def gate_line() -> str:
    h = bp.load("state/gate-backtest-results.json", {}).get("horizons", {})
    parts = []
    for y in ("1", "2", "3"):
        rr, wt = (h.get(y) or {}).get("research-ready", {}), (h.get(y) or {}).get("watch", {})
        if rr.get("n") and wt.get("n"):
            parts.append(f"<tr><td>{y} 年</td><td>{rr['n']}</td><td>{rr['medianExcess']:+.0%}</td><td>{wt['n']}</td><td>{wt['medianExcess']:+.0%}</td></tr>")
    return table(["期限", "research-ready 家次", "中位超额（对 XBI）", "watch 家次", "中位超额"], "".join(parts)) if parts else ""


def stat_cards(items: list[tuple[str, str]]) -> str:
    return '<div class="stats">' + "".join(f'<div><b>{esc(v)}</b><span>{esc(k)}</span></div>' for k, v in items) + "</div>"


def evidence(title: str) -> str:
    """What to put on screen for each part of the script."""
    if title.startswith("一"):
        s_sum, s_rows = bp.sbir_rows(5)
        fd = bp.load("state/form-d-radar.json", {}).get("filings", [])
        sb = bp.load("state/nih-sbir.json", {}).get("companies", [])
        return (stat_cards([("近 90 天医疗 Form D", str(len(fd))), ("NIH 资助的 AI 医疗小公司", str(len(sb))), ("其中二期", str(sum(1 for c in sb if c.get("phase2"))))])
                + "<h4>私募新公司里对得上的核心人物</h4>" + table(["公司", "已售金额", "线索"], bp.newco_rows(4))
                + f"<h4>NIH SBIR 资助（{esc(s_sum)}）</h4>" + table(["公司", "二期/一期", "资助合计", "金额最大的项目"], s_rows))
    if title.startswith("二"):
        line = next((l for l in (ROOT / "outputs/pharma-deals-ind.md").read_text(encoding="utf-8").splitlines() if l.startswith("IND 生效")), "")
        nums = re.findall(r"(\d+) 条", line)
        return stat_cards([("大药厂新合作（9–11 月）", nums[1] if len(nums) > 1 else "—"), ("IND 生效", nums[0] if nums else "—"),
                           ("首位患者入组", nums[-1] if nums else "—")]) + f'<p class="src">来源：outputs/pharma-deals-ind.md。{esc(line[:160])}</p>'
    if title.startswith("三"):
        return table(["假设", "结果", "结论"], ledger_rows(("内部人买入", "基金首次过")))
    if title.startswith("四之二"):
        summary, ev, live = bp.departure_module()
        return (table(["档位", "全样本次数", "6 个月中位", "12 个月中位", "检验期 3 / 6 个月"], ev)
                + "<h4>现在单子和深审公司的离任</h4>" + table(["公司", "日期", "结论（总分）", "加分信号", "减分信号", "公告原文"], live)
                + f'<p class="src">{esc(summary)}</p>')
    if title.startswith("四"):
        k = bp.load("state/key-people.json", {}).get("summary", {})
        return (stat_cards([("追踪公司", str(k.get("companies", "—"))), ("核心人物", str(k.get("keyPeople", "—"))), ("其中科研岗位", str(k.get("scientists", "—")))])
                + "<h4>管理层变化（近 60 天）</h4>" + table(["日期", "公司", "变化", "公告原文"], mgmt_rows()))
    if title.startswith("五"):
        return table(["假设", "结果", "结论"], ledger_rows(("FDA 拒批信",)))
    if title.startswith("六"):
        x_sum, x_rows = bp.xcheck_rows()
        return ("<h4>今天的单子（纸面模拟，需人工批准）</h4>" + table(["公司", "动作", "现价", "限价", "安全底线", "说明"], tickets_rows())
                + "<h4>限价靠不靠谱：反向 DCF、行业倍数、分析师目标价</h4>"
                + table(["公司", "现价", "价格隐含年增长（同行 / 行业倍数）", "公司最近增速", "限价（同行 / 行业倍数）", "分析师平均目标价"], x_rows)
                + f'<p class="src">{esc(x_sum)}</p><h4>上调指引的回测</h4><p class="src">{esc(bp.guidance_text())}</p>')
    if title.startswith("七"):
        return table(["日期", "公司", "动作", "事件"], bp.event_rows(8))
    if title.startswith("八"):
        return ("<h4>回测总账（多重检验校正）</h4>" + f'<p class="src">{esc(bp.ledger_summary())}</p>'
                + table(["假设", "结果", "结论"], ledger_rows(("高管离任打分", "上调指引后 20 日大涨", "上调指引后 20 日大跌", "宣布首位患者", "Serenity 门槛")))
                + "<h4>Serenity 门槛历史回测（2019–2023 年 7 个时点）</h4>" + gate_line())
    if title.startswith("九"):
        return table(["项目", "现在", "状态"], bp.readiness_rows())
    return ""


CSS = """
/* VOICE work: a speaker's companion, read at a glance while talking
   IDEA a presenter's run sheet: the order of the talk on the left, words and evidence side by side
   PICTURE the evidence panel of each part (tables and figures from today's data)
   COLOUR white ground, navy ink, one magenta accent for buys and the current part
   TYPE Red Hat Display + Red Hat Text / Noto Sans SC
   LAYOUT laptop: fixed contents rail left, each part as two columns (words | evidence); phone: rail behind a button, one column */
:root{--bg:#ffffff;--ink:#0b1f4b;--muted:#4d5d82;--line:#dfe5f2;--panel:#f4f6fb;--accent:#e0115f;--accent-soft:#fde7ef;--ok:#0d7a4f;--warn:#9a6a00;--starter:#b8538a;--wait:#8a97b5}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#070f26;--ink:#e9eefb;--muted:#9fb0d6;--line:#1e2c55;--panel:#0c1838;--accent:#ff4d8d;--accent-soft:#2a1430;--ok:#4fd39b;--warn:#f0c35a;--starter:#e58bb7;--wait:#5f6f96}}
:root[data-theme="dark"]{--bg:#070f26;--ink:#e9eefb;--muted:#9fb0d6;--line:#1e2c55;--panel:#0c1838;--accent:#ff4d8d;--accent-soft:#2a1430;--ok:#4fd39b;--warn:#f0c35a;--starter:#e58bb7;--wait:#5f6f96}
html{scroll-padding-top:16px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 "Red Hat Text","Noto Sans SC",system-ui,sans-serif;overflow-x:clip}
.rail{position:fixed;top:0;left:0;bottom:0;width:250px;box-sizing:border-box;overflow-y:auto;border-right:1px solid var(--line);background:var(--panel);
  padding:calc(22px + env(safe-area-inset-top,0px)) 14px 22px calc(18px + env(safe-area-inset-left,0px));z-index:20}
.rail h2{font:700 17px/1.3 "Red Hat Display","Noto Sans SC",sans-serif;margin:0 0 4px}
.rail p{font-size:13px;color:var(--muted);margin:0 0 14px}
.rail ol{list-style:none;margin:0;padding:0}
.rail a{display:flex;justify-content:space-between;gap:8px;padding:7px 9px;border-radius:6px;color:var(--ink);text-decoration:none;font-size:14.5px;line-height:1.35;border-left:3px solid transparent}
.rail a small{color:var(--muted);white-space:nowrap;font-size:12.5px}
.rail a:hover{background:var(--accent-soft)}
.rail a.on{border-left-color:var(--accent);background:var(--accent-soft);font-weight:700}
.rail a.key::after{content:"重点";font-size:11px;color:var(--accent);border:1px solid var(--accent);border-radius:4px;padding:0 4px;margin-left:auto}
main{margin-left:250px;padding:28px max(4vw,16px,env(safe-area-inset-right,0px)) 80px max(4vw,16px)}
header.intro{max-width:1180px;margin:0 0 18px}
h1{font:700 clamp(30px,3.6vw,42px)/1.1 "Red Hat Display","Noto Sans SC",sans-serif;letter-spacing:-.02em;margin:0 0 8px}
.intro p{color:var(--muted);margin:4px 0;max-width:80ch}
section.part{max-width:1180px;border-top:1px solid var(--line);padding:26px 0 30px}
section.part h2{font:700 24px/1.25 "Red Hat Display","Noto Sans SC",sans-serif;margin:0 0 14px;display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
section.part h2 small{font:500 13px "Red Hat Text",sans-serif;color:var(--muted)}
.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:28px;align-items:start}
.cols.solo{grid-template-columns:minmax(0,1fr)}
.say p{margin:0 0 12px}
.say .q{border-left:3px solid var(--line);padding:2px 0 2px 12px;margin:0 0 14px}
.say .q b{display:block}
.show{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:16px;min-width:0}
.show h4{font:700 14px "Red Hat Text",sans-serif;color:var(--muted);margin:16px 0 6px}
.show h4:first-child{margin-top:0}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;padding:7px 6px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:12.5px;color:var(--muted);font-weight:700}
td a{color:inherit}
.yes{color:var(--ok);font-weight:700}.no{color:var(--muted)}.wip{color:var(--warn);font-weight:700}
.a-buy{color:var(--accent);font-weight:700}.a-starter{color:var(--starter);font-weight:700}.a-wait{color:var(--wait)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin-bottom:6px}
.stats div{background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:10px 12px}
.stats b{display:block;font:700 26px/1.1 "Red Hat Display",sans-serif}
.stats span{font-size:13px;color:var(--muted)}
.src{font-size:13.5px;color:var(--muted);margin:8px 0 0}
.menu{display:none;position:fixed;left:calc(14px + env(safe-area-inset-left,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:21;
  padding:10px 16px;border-radius:999px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:700 14px "Red Hat Text",sans-serif;box-shadow:0 2px 12px rgba(0,0,0,.18)}
@media (max-width:1100px){.cols{grid-template-columns:minmax(0,1fr)}}
@media (max-width:860px){.rail{transform:translateX(-105%);transition:transform .2s;box-shadow:2px 0 16px rgba(0,0,0,.2)}.rail.open{transform:none}main{margin-left:0}.menu{display:block}}
"""

JS = """
<script>
{
  const rail = document.querySelector('.rail'), links = [...rail.querySelectorAll('a')];
  document.querySelector('.menu').addEventListener('click', () => rail.classList.toggle('open'));
  links.forEach(a => a.addEventListener('click', () => rail.classList.remove('open')));
  const parts = links.map(a => document.getElementById(a.getAttribute('href').slice(1)));
  const mark = () => { let cur = parts[0];
    for (const p of parts) if (p && p.getBoundingClientRect().top < 140) cur = p;
    links.forEach(a => a.classList.toggle('on', cur && a.getAttribute('href') === '#' + cur.id)); };
  addEventListener('scroll', mark, {passive: true}); mark();
}
</script>
"""


def build() -> str:
    head, parts = sections(SCRIPT.read_text(encoding="utf-8"))
    nav, body = "", ""
    for i, p in enumerate(parts, 1):
        m = re.match(r"(.+?)（(.+?)）$", p["title"])
        name, timing = (m.group(1), m.group(2)) if m else (p["title"], "")
        key = "重点" in timing
        timing = timing.replace("，重点", "").replace("重点", "").strip("，")
        pid = f"p{i}"
        nav += f'<li><a href="#{pid}" class="{"key" if key else ""}">{esc(name)}<small>{esc(timing)}</small></a></li>'
        say = "".join(f"<p>{inline(x)}</p>" for x in p["paras"])
        for b in p["bullets"]:                          # the backup Q&A: question in bold, answer below
            q = re.match(r"\*\*(.+?)\*\*\s*(.*)", b)
            say += (f'<div class="q"><b>{esc(q.group(1))}</b>{inline(q.group(2))}</div>' if q else f"<p>{inline(b)}</p>")
        show = evidence(name)
        body += (f'<section class="part" id="{pid}"><h2>{esc(name)}<small>{esc(timing)}</small></h2>'
                 f'<div class="cols{"" if show else " solo"}"><div class="say">{say}</div>{f"<div class=show>{show}</div>" if show else ""}</div></section>')
    asof = next((re.sub(r"（.*?）", "", n.split("。")[0]) + "。" for n in head if n.startswith("数字截至")), "")
    notes = f"<p>{inline(asof)}</p>" if asof else ""
    return (f'<title>研究代理讲稿</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500;700&family=Red+Hat+Text:wght@400;500;700&family=Noto+Sans+SC:wght@400;500;700&display=swap">\n'
            f"<style>{CSS}</style>\n"
            f'<nav class="rail" aria-label="讲稿目录"><h2>讲稿目录</h2><p>按讲的顺序；"重点"是要多停留的部分。</p><ol>{nav}</ol></nav>'
            '<button class="menu" type="button">目录</button>'
            f'<main><header class="intro"><h1>AI 医疗研究代理 · 讲稿</h1>{notes}'
            '<p>左边目录只放要讲的部分；每一部分左栏是要说的话，右栏是对应的数据，都来自今天的运行。所有单子都是纸面模拟，需要人工批准。</p></header>'
            f"{body}</main>{JS}")


def main() -> None:
    OUTPUT.write_text(build(), encoding="utf-8")
    print(str(OUTPUT))


if __name__ == "__main__":
    main()
