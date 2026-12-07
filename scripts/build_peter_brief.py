"""Peter's one-page demo brief, rebuilt from today's data so it never goes stale.

Fills docs/templates/peter-brief.html with: research-ready count, simulated buys and starters, total paper weight,
matured scorable samples, why the top-ranked company is or is not a buy today, outbreak replay results, the under-$1B
AI companies that pass the hard filter, and today's price against each company's order range. Writes
dashboard/dist/brief.html. No model is used.

    python3 scripts/build_peter_brief.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "docs/templates/peter-brief.html"
OUTPUT = ROOT / "dashboard/dist/brief.html"
NEGATIVE = re.compile(r"失败|下滑|下降|下调|削减|竞争|延迟|推迟|稀释|拒|亏损|终止|不足|流失|召回|诉讼|关税", re.I)
ACTION_ZH = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待", "avoid": "回避"}


def load(name: str, default):
    try:
        return json.loads((ROOT / name).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def rank_note(ranking: list[dict], tickets: dict) -> str:
    if not ranking:
        return ""
    top = ranking[0]["ticker"]
    tk = tickets.get(top) or {}
    reasons = " ".join(tk.get("reasons", []))
    if tk.get("action") == "buy":
        return f"{top} 排名第一，价格也在区间内，给出模拟买入。"
    if "below the safety floor" in reasons:
        return f"{top} 排名第一，但现价跌到了熊市底价以下，所以只给试探仓，要先有人确认没有基本面问题。"
    if tk.get("price") and tk.get("limitPrice") and tk["price"] > tk["limitPrice"]:
        return f"{top} 排名第一，但现价比限价高 {tk['price'] / tk['limitPrice'] - 1:.0%}，所以等待。"
    return f"{top} 排名第一，当前动作是{ACTION_ZH.get(tk.get('action'), '等待')}。"


ITEM_ZH = {"2.02": "季报", "5.02": "高管变动", "1.01": "重大协议", "8.01": "其他事项"}


def below_floor_text(tickets: dict) -> str:
    """Which tickets sit below their safety floor, how the stock moved against XBI and peers, and the filing it started
    from (order_tickets belowFloorContext). Written from today's data, so it never repeats an outdated explanation."""
    parts = []
    for t, tk in sorted(tickets.items()):
        ctx = tk.get("belowFloorContext") or {}
        m = (ctx.get("market") or {}).get("20") or {}
        if not m:
            continue
        line = f"{t} 近 20 个交易日 {m['stockReturn']:+.0%}（XBI {m['xbiReturn']:+.0%}，同行中位数 {m['peerMedianReturn']:+.0%}，{m.get('assessment', '')}）"
        reports = [f for f in ctx.get("filings", []) if "2.02" in (f.get("items") or "") or (f.get("title") or "").startswith("6-K")]
        if reports:
            first = min(reports, key=lambda f: f["date"])
            line += f"，起点是 {first['date'][5:]} 的{'季报 6-K' if first['title'].startswith('6-K') else '季报 8-K'}"
        g = ctx.get("guidance")
        if g:
            line += "，" + {"raised": "但季报上调了全年指引", "lowered": "季报下调了全年指引", "narrowed": "季报收窄了全年指引",
                           "upper end": "季报预计达到指引上沿", "reaffirmed": "季报维持全年指引"}[g["direction"]]
        parts.append(line)
    if not parts:
        return "今天没有公司跌破安全底线。"
    return "；".join(parts) + "。这几家只给试探仓，要先读完季报、确认不是基本面变坏，再决定是否升为正常仓位。"


def chart_rows(tickets: dict, companies: dict, limit: int = 14) -> list[dict]:
    order = {"buy": 0, "starter": 1, "wait": 2}
    picked = [t for t, x in tickets.items() if x.get("action") in ("buy", "starter")]
    picked += [t for t, c in companies.items() if c.get("serenity") == "research-ready" and t not in picked]
    picked += [t for t, c in companies.items() if c.get("track") == "ai" and c.get("pass") and (c.get("marketCapM") or 9e9) <= 1000 and t not in picked]
    rows = []
    for t in picked:
        x = tickets.get(t) or {}
        if not (x.get("price") and x.get("limitPrice") and x.get("action") in order):
            continue
        reasons = " ".join(x.get("reasons", []))
        note = "净现金法" if "net cash" in reasons else "深度折价，先查原因" if "Deep discount" in reasons else None
        row = {"t": t, "n": (companies.get(t) or {}).get("company") or x.get("company") or t, "a": x["action"],
               "p": round(x["price"], 2), "lim": round(x["limitPrice"], 2), "fl": round(x.get("safetyFloor") or x["limitPrice"], 2)}
        if x["action"] in ("buy", "starter") and x.get("positionPct"):
            row["w"] = f"{x['positionPct'] * 100:g}%"
        if note:
            row["note"] = note
        rows.append(row)
    rows.sort(key=lambda r: (order[r["a"]], r["p"] / r["lim"]))
    return rows[:limit]


def under_1b(companies: dict, tickets: dict, cites: dict) -> tuple[int, str]:
    rows = sorted((c for c in companies.values() if c.get("track") == "ai" and c.get("pass") and (c.get("marketCapM") or 9e9) <= 1000),
                  key=lambda c: -(c.get("completeness") or 0))
    parts = []
    for c in rows[:4]:
        t, x = c["ticker"], tickets.get(c["ticker"]) or {}
        falsifiers = [str(f) for f in ((cites.get(t) or {}).get("gates", {}).get("counter_thesis", {}).get("falsifiers") or [])]
        risk = next((f for f in falsifiers if NEGATIVE.search(f)), None)
        price = f"现价 ${x['price']:.2f}，限价 ${x['limitPrice']:.2f}，" if x.get("price") and x.get("limitPrice") else ""
        parts.append(f"<p><b>{esc(t)}</b> · ${c.get('marketCapM', 0) / 100:.1f} 亿 · {esc(c.get('serenity') or '')}。{esc(price)}"
                     f"{esc(ACTION_ZH.get(x.get('action'), '无下单建议'))}。" + (f"主要风险：{esc(risk[:80])}" if risk else "") + "</p>")
    return len(rows), "\n        ".join(parts)


def changes_line(c: dict) -> str:
    """One sentence: what changed since the last run."""
    if not c.get("since"):
        return "这是第一份快照，还没有可对比的上一次运行。"
    near = c.get("nearLimit") or []
    near_txt = ("接近买入区间：" + "、".join(f"{r['ticker']} 高出限价 {r['gap']:.1%}" for r in near) + "。") if near else ""
    if c.get("quiet"):
        return f"与 {c['since']} 的运行相比：research-ready 名单、下单动作、门槛结论和限价都没有变化。" + near_txt
    gate_zh = {"supply_chain_map": "供应链", "chokepoint_evidence": "卡脖子证据", "customer_dependency": "客户", "pure_play": "AI 纯度",
               "multi_node_control": "多环节控制", "earnings_validation": "财报", "counter_thesis": "反方", "management_governance": "治理"}
    parts = []
    if c.get("enteredResearchReady"):
        parts.append("research-ready 新进 " + "、".join(c["enteredResearchReady"]))
    if c.get("leftResearchReady"):
        parts.append("掉出 " + "、".join(c["leftResearchReady"]))
    parts += [f"{a['ticker']} 下单动作 {ACTION_ZH.get(a['from'], a['from'] or '无')} → {ACTION_ZH.get(a['to'], a['to'] or '无')}" for a in c.get("ticketActions", [])]
    parts += [f"{g['ticker']} {gate_zh.get(g['gate'], g['gate'])}门槛 {g['from']} → {g['to']}" for g in c.get("gateFlips", [])]
    return f"与 {c['since']} 的运行相比：" + "；".join(parts) + "。" + near_txt


def build() -> str:
    tickets = {t["ticker"]: t for t in load("state/order-tickets.json", {}).get("tickets", [])}
    payload = load("state/order-tickets.json", {})
    flt = load("state/candidate-filter.json", {})
    companies = flt.get("companies", {}) if isinstance(flt.get("companies"), dict) else {}
    ranking = load("state/ai-medicine-top5.json", {}).get("ranking", [])
    cites = load("state/serenity-claude-citations.json", {}).get("companies", {})
    fund = load("state/fund-vs-serenity.json", {}).get("horizons", {})
    replay = load("state/replay-summary.json", {}).get("completedOrSilent", [])
    hits = [c["case"] for c in replay if c.get("verdict") == "hit"]
    misses = [c["case"] for c in replay if c.get("verdict") == "missed-detection"]
    matured = ((fund.get("20") or {}).get("groups", {}).get("serenity") or {}).get("samples", 0)
    count, under = under_1b(companies, tickets, cites)
    values = {
        "RR": sum(c.get("serenity") == "research-ready" for c in companies.values()),
        "BUYS": sum(x.get("action") == "buy" for x in tickets.values()),
        "STARTERS": sum(x.get("action") == "starter" for x in tickets.values()),
        "WEIGHT": f"{(payload.get('totals') or {}).get('positionPct', 0) * 100:g}%",
        "MATURED": matured,
        "RANK_NOTE": rank_note(ranking, tickets),
        "PRICE_DATE": max((x.get("priceDate") or "" for x in tickets.values()), default=""),
        "REPLAY_TEXT": (f"回放 {len(replay)} 次疫情：{'、'.join(hits) or '无'} 提前检出，{'、'.join(misses) or '无'} 漏检" if replay else "尚未回放"),
        "REPLAY_SCORE": f"{len(hits)} / {len(replay)}" if replay else "—",
        "UNDER1B_COUNT": count,
        "UNDER1B": under,
        "BELOW_FLOOR": below_floor_text(tickets),
        "CHANGES": changes_line(load("state/daily-changes.json", {})),
        "ROWS": json.dumps(chart_rows(tickets, companies), ensure_ascii=False).replace("</", "<\\/"),   # safe inside <script>
    }
    text = TEMPLATE.read_text(encoding="utf-8")
    for key, value in values.items():
        safe = value if key in ("UNDER1B", "ROWS") else esc(value)   # UNDER1B is built from escaped parts; ROWS is JSON
        text = text.replace("{{" + key + "}}", str(safe))
    leftover = re.findall(r"\{\{\w+\}\}", text)
    if leftover:
        raise SystemExit(f"unfilled placeholders: {leftover}")
    return text


def main() -> None:
    OUTPUT.write_text(build(), encoding="utf-8")
    print(json.dumps({"output": str(OUTPUT)}))


if __name__ == "__main__":
    main()
