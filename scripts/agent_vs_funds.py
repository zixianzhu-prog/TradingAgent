"""The agent on the same scorecard as the specialist funds.

Peter's goal is to match our top choices to top funds. The 13F track records score every new fund position since 2018;
this puts the agent's own picks through the same arithmetic so the two can be read side by side.

Method (pre-registered 2026-12-16, before reading the results; see docs/agent-memory.md):
- Agent picks: the research-ready companies of the Serenity gate backtest at its 10 dates (2019-2025), graded only on
  filings dated on or before each date. Entry: the first close after the date. Watch companies are shown as a second
  row; every company the screen looked at is the agent's base rate.
- Fund picks: the new positions of the 13F track records (state/fund-13f-history.json). Entry: the first close after
  the 13F went public.
- Same arithmetic for both (fund_13f_history.outcome): return minus XBI over 120 (primary) and 252 trading days; a
  stock that stopped trading is carried at its last close. Also the maximum drawdown of the stock over the holding
  period (from the entry close to each later close's fall below its running peak).
- (1) League table: the agent placed among the 26 funds, by median 120-day excess; descriptive only.
- (2) Same window: agent research-ready vs fund new positions that went public within 91 days of the gate date,
  permutation test, into the backtest ledger.
- (3) Drawdown: median maximum drawdown, descriptive only.
- (4) Who came first: for each research-ready company, any specialist fund new position in the same company within a
  year either side of the agent's first research-ready date.

Limits: the gate backtest has look-ahead risk (the extracting model may know later outcomes), so the agent's row
leans optimistic. Both sides miss delisted companies Yahoo no longer prices. No model calls.

    ai-fund-lab/.venv/bin/python -I scripts/agent_vs_funds.py
"""
from __future__ import annotations

import json
import random
import statistics
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import fund_13f_history as fh  # noqa: E402
import gate_backtest as gb  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/agent-vs-funds.json"
REPORT = ROOT / "outputs/agent-vs-funds.md"
WINDOW = 91
LEAD = 365
MIN_LEAGUE = 20


def drawdown(series: dict[str, float], xbi: dict[str, float], visible: str, horizon: int) -> float | None:
    """Largest fall from a running peak, entry close to the horizon (negative or 0); None if not matured or no price."""
    xdays = sorted(d for d in xbi if d > visible)
    if len(xdays) <= horizon:
        return None
    start, end = xdays[0], xdays[horizon]
    path = [series[d] for d in sorted(series) if start <= d <= end]
    if not path or min(d for d in series if d >= start) > xdays[min(5, len(xdays) - 1)]:
        return None
    peak, worst = path[0], 0.0
    for p in path:
        peak = max(peak, p)
        worst = min(worst, p / peak - 1)
    return round(worst, 4)


def agent_picks(snaps: list[dict]) -> list[dict]:
    rows = []
    for s in snaps:
        for c in s["companies"]:
            g = (c.get("gates") or {}).get("decision")
            if g in ("research-ready", "watch", "reject", "not-ai-medicine"):   # "incomplete" is still being graded
                rows.append({"ticker": c["ticker"], "visible": s["as_of"], "group": g, "company": c.get("company")})
    return rows


def score(rows: list[dict], px: dict) -> None:
    xbi = px.get("XBI", {})
    for r in rows:
        series = px.get(r.get("ticker") or "") or {}
        r["outcomes"] = {str(h): fh.outcome(series, xbi, r["visible"], h) if series else {"missing": True} for h in fh.HORIZONS}
        r["drawdown"] = drawdown(series, xbi, r["visible"], 120) if series else None


def summary(rows: list[dict], horizon: int = 120) -> dict:
    s = fh.stats(fh.values(rows, horizon))
    dd = [r["drawdown"] for r in rows if r.get("drawdown") is not None and (r["outcomes"][str(horizon)] or {}).get("excess") is not None]
    s["drawdown"] = round(statistics.median(dd), 4) if dd else None
    s["companies"] = len({r["ticker"] for r in rows if (r["outcomes"][str(horizon)] or {}).get("excess") is not None})
    s["missing"] = sum(1 for r in rows if (r["outcomes"][str(horizon)] or {}).get("missing"))
    return s


def company_interval(rows: list[dict], horizon: int = 120, draws: int = 4000, seed: int = 5) -> list[float] | None:
    """90% interval of the median, resampling whole companies (a company recurs across gate dates)."""
    by = {}
    for r in rows:
        x = (r["outcomes"][str(horizon)] or {}).get("excess")
        if x is not None:
            by.setdefault(r["ticker"], []).append(x)
    if len(by) < 5:
        return None
    rng, keys, meds = random.Random(seed), list(by), []
    for _ in range(draws):
        sample = [x for k in rng.choices(keys, k=len(keys)) for x in by[k]]
        meds.append(statistics.median(sample))
    meds.sort()
    return [round(meds[int(0.05 * draws)], 4), round(meds[int(0.95 * draws)], 4)]


def same_window(picks: list[dict], funds: list[dict], days: int = WINDOW) -> list[dict]:
    dates = sorted({p["visible"] for p in picks})
    keep = []
    for e in funds:
        v = date.fromisoformat(e["visible"])
        if any(abs((v - date.fromisoformat(d)).days) <= days for d in dates):
            keep.append(e)
    return keep


def first_mover(ready: list[dict], funds: list[dict], days: int = LEAD) -> list[dict]:
    first = {}
    for r in sorted(ready, key=lambda r: r["visible"]):
        first.setdefault(r["ticker"], r)
    out = []
    for t, r in sorted(first.items()):
        a = date.fromisoformat(r["visible"])
        near = sorted((e for e in funds if e.get("ticker") == t and abs((date.fromisoformat(e["visible"]) - a).days) <= days),
                      key=lambda e: e["visible"])
        if not near:
            out.append({"ticker": t, "agent": r["visible"], "verdict": "no-fund"})
            continue
        before = [e for e in near if e["visible"] <= r["visible"]]
        out.append({"ticker": t, "agent": r["visible"], "verdict": "fund-first" if before else "agent-first",
                    "funds": [{"fund": e["fund"], "visible": e["visible"], "weight": e.get("weight")} for e in near]})
    return out


def live_record(snap_dir: Path, funds: list[dict], px: dict, start: str = "2026-11-01") -> dict:
    """The agent's live tickets since the daily snapshots began: each buy/starter from the first day it appeared, from the
    next close. Funds: 13F new positions public since `start`. Nothing is mature yet; to-date figures are interim only."""
    xbi = px.get("XBI", {})
    first, waits = {}, {}
    for path in sorted(snap_dir.glob("*.json")):
        try:
            snap = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        for t, x in (snap.get("tickets") or {}).items():
            if x.get("action") in ("buy", "starter") and t not in first:
                first[t] = {"ticker": t, "visible": snap.get("date") or path.stem, "action": x["action"], "limit": x.get("limit")}
            # Control, pre-registered 2026-12-20: the first day each company appeared as "wait".
            if x.get("action") == "wait" and t not in waits:
                waits[t] = {"ticker": t, "visible": snap.get("date") or path.stem, "action": "wait", "limit": x.get("limit")}
    def to_date(r):
        series = px.get(r.get("ticker") or "") or {}
        days = sorted(d for d in xbi if d > r["visible"])
        if not series or not days:
            return None
        entry = next((d for d in sorted(series) if d >= days[0]), None)
        if not entry:
            return None
        last, xl = max(series), max(xbi)
        return {"sessions": len([d for d in days if d <= xl]), "excess": round(series[last] / series[entry] - 1 - (xbi[xl] / xbi[days[0]] - 1), 4)}
    rows = []
    for r in sorted(first.values(), key=lambda r: (r["visible"], r["ticker"])):
        rows.append({**r, **(to_date(r) or {})})
    recent = [e for e in funds if e["visible"] >= start and e.get("ticker")]
    fund_rows = [x for x in (to_date(e) for e in recent) if x]
    vals = [r["excess"] for r in rows if r.get("excess") is not None]
    fvals = [r["excess"] for r in fund_rows]
    matured = {h: sum(1 for r in rows if (r.get("sessions") or 0) >= h) for h in (20, 60, 120)}
    wait_rows = [{**r, **(to_date(r) or {})} for r in sorted(waits.values(), key=lambda r: (r["visible"], r["ticker"])) if r["ticker"] not in first]
    wvals = [r["excess"] for r in wait_rows if r.get("excess") is not None]
    return {"since": min((r["visible"] for r in rows), default=None), "tickets": rows, "matured": matured,
            "waits": wait_rows, "waitsToDate": {"n": len(wvals), "median": round(statistics.median(wvals), 4) if wvals else None,
                                                 "matured120": sum(1 for r in wait_rows if (r.get("sessions") or 0) >= 120)},
            "agentToDate": {"n": len(vals), "median": round(statistics.median(vals), 4) if vals else None},
            "fundsToDate": {"n": len(fvals), "median": round(statistics.median(fvals), 4) if fvals else None}}


def overlap_groups(ready: list[dict], funds: list[dict], gated: set[tuple[str, str]], days: int = LEAD) -> dict:
    """Pre-registered 2026-12-17: research-ready picks a specialist fund also opened within a year either side (both),
    those it did not (agent only), and fund new positions in the same windows on companies not research-ready then."""
    by_ticker = {}
    for e in funds:
        if e.get("ticker"):
            by_ticker.setdefault(e["ticker"], []).append(date.fromisoformat(e["visible"]))
    both, alone = [], []
    for r in ready:
        a = date.fromisoformat(r["visible"])
        (both if any(abs((v - a).days) <= days for v in by_ticker.get(r["ticker"], [])) else alone).append(r)
    ready_at = {(r["ticker"], r["visible"]) for r in ready}
    dates = sorted({r["visible"] for r in ready})
    fund_only = []
    for e in same_window(ready, funds):
        v = date.fromisoformat(e["visible"])
        near = min(dates, key=lambda d: abs((date.fromisoformat(d) - v).days))
        if (e.get("ticker"), near) not in ready_at:
            fund_only.append(e)
    pick = lambda rows: [r for r in rows if (r["ticker"], r["visible"]) in gated]
    return {"both": both, "agentOnly": alone, "fundOnly": fund_only, "bothInRange": pick(both), "agentOnlyInRange": pick(alone)}


def league(funds: list[dict], agent: dict) -> list[dict]:
    rows = []
    for name in sorted({e["fund"] for e in funds}):
        s = summary([e for e in funds if e["fund"] == name])
        rows.append({"name": name, "kind": "fund", **s})
    rows += [{"name": k, "kind": "agent", **v} for k, v in agent.items()]
    ranked = sorted((r for r in rows if r["n"] >= MIN_LEAGUE and r["median"] is not None), key=lambda r: -r["median"])
    for i, r in enumerate(ranked, 1):
        r["rank"] = i
    return sorted(rows, key=lambda r: (r.get("rank") or 999, -r["n"]))


def pct(x):
    return "—" if x is None else f"{x:+.1%}"


def hit(x):
    return "—" if x is None else f"{x:.0%}"


def render(p: dict) -> str:
    a, w, f = p["groups"]["research-ready"], p["sameWindow"], p["groups"]["funds"]
    lines = ["# Agent 和专业基金同场比较", "", f"生成时间：{p['generatedAt']}", "", p["method"], "",
             "## 结论", "",
             f"- Agent research-ready：{a['n']} 次（{a['companies']} 家公司），120 个交易日相对 XBI 中位数 {pct(a['median'])}"
             f"（按公司重抽样 90% 区间 {pct((p['interval'] or [None])[0])} 至 {pct((p['interval'] or [None, None])[1])}），"
             f"跑赢 {a['hit']:.0%}，持有期最大回撤中位数 {pct(a['drawdown'])}。",
             f"- 同期（门槛日期前后 {WINDOW} 天公开）的基金新建仓：{w['n']} 次，中位数 {pct(w['median'])}，跑赢 {w['hit']:.0%}，"
             f"回撤中位数 {pct(w['drawdown'])}。置换检验 p = {p['test']['p']}（进回测总账）。",
             f"- 全部基金新建仓：{f['n']} 次，中位数 {pct(f['median'])}，跑赢 {f['hit']:.0%}。",
             f"- 排行榜（样本至少 {MIN_LEAGUE}）：Agent research-ready 排第 {p['agentRank'] or '—'} / {p['ranked']}。",
             f"- Agent 门槛 + 价格区间（research-ready 且当时价格在限价以内，见 outputs/gate-price-backtest.md）："
             f"{p['groups']['gatePrice']['n']} 次，中位数 {pct(p['groups']['gatePrice']['median'])}，跑赢 {hit(p['groups']['gatePrice']['hit'])}，"
             f"排第 {next((r.get('rank') for r in p['league'] if r['name'] == 'Agent 门槛 + 价格区间'), '—')}。",
             f"- 价格规则买入信号（看到上面结果后才加，事后补充、只作描述，用的是今天覆盖的公司，幸存者偏差大）："
             f"{p['groups']['orderRule']['n']} 次，中位数 {pct(p['groups']['orderRule']['median'])}，跑赢 {hit(p['groups']['orderRule']['hit'])}。",
             "- 前视偏差：门槛回测的模型可能知道后来的结果，Agent 这一行偏乐观；两边都缺退市公司。",
             "", "## 排行榜（120 个交易日，相对 XBI）", "",
             "| 名次 | 谁 | 样本 | 公司数 | 中位数 | 平均 | 跑赢 | 最大回撤中位数 | 缺股价 |", "|---:|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in p["league"]:
        name = f"**{r['name']}**" if r["kind"] == "agent" else r["name"]
        lines.append(f"| {r.get('rank', '—')} | {name} | {r['n']} | {r['companies']} | {pct(r['median'])} | {pct(r['mean'])} | "
                     f"{hit(r['hit'])} | {pct(r['drawdown'])} | {r['missing']} |")
    lv = p.get("live") or {}
    if lv.get("tickets"):
        lines += ["", "## 上线以来的真实记录（未成熟，只是中期数字）", "",
                  f"每日快照从 {lv['since']} 起冻结每张单子。买入或试探仓第一次出现后，从下一个收盘价起算；基金用 2026-11 起公开的 13F 新建仓。"
                  f"满 20/60/120 个交易日的单子：{lv['matured'][20]}/{lv['matured'][60]}/{lv['matured'][120]} 张。", "",
                  f"至今相对 XBI：Agent {lv['agentToDate']['n']} 张中位数 {pct(lv['agentToDate']['median'])}；基金新建仓 {lv['fundsToDate']['n']} 次中位数 {pct(lv['fundsToDate']['median'])}。", "",
                  "| 首次出现 | 公司 | 动作 | 限价 | 已过交易日 | 至今相对 XBI |", "|---|---|---|---:|---:|---:|"]
        for r in lv["tickets"]:
            lines.append(f"| {r['visible']} | {r['ticker']} | {r['action']} | {r.get('limit') or '—'} | {r.get('sessions', '—')} | {pct(r.get('excess'))} |")
    ov = p.get("overlap") or {}
    if ov:
        names = {"both": "两边都选（Agent research-ready，前后一年内有专业基金新建仓）", "agentOnly": "只有 Agent 选",
                 "fundOnly": "只有基金选（同期新建仓，当时不是 research-ready）", "bothInRange": "两边都选，且在限价以内",
                 "agentOnlyInRange": "只有 Agent 选，且在限价以内"}
        lines += ["", "## 重合的公司表现如何", "", f"两边都选 vs 只有 Agent 选：p = {p['overlapTest']['p']}。", "",
                  "| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 | 1 年中位数 |", "|---|---:|---:|---:|---:|---:|---:|"]
        for k, v in ov.items():
            a, y = v["120"], v["252"]
            lines.append(f"| {names[k]} | {a['n']} | {a['companies']} | {pct(a['median'])} | {hit(a['hit'])} | {pct(a['drawdown'])} | {pct(y['median'])} |")
    lines += ["", "## 1 年（252 个交易日）", "", "| 组 | 样本 | 中位数 | 平均 | 跑赢 |", "|---|---:|---:|---:|---:|"]
    for k, s in p["year"].items():
        lines.append(f"| {k} | {s['n']} | {pct(s['median'])} | {pct(s['mean'])} | {hit(s['hit'])} |")
    c = p["firstMover"]
    count = {v: sum(1 for r in c if r["verdict"] == v) for v in ("agent-first", "fund-first", "no-fund")}
    lines += ["", "## 谁先发现", "",
              f"Agent 首次判为 research-ready 前后一年内，有专业基金新建仓的：Agent 先 {count['agent-first']} 家，基金先 "
              f"{count['fund-first']} 家，期间没有基金新建仓 {count['no-fund']} 家。", "",
              "| 公司 | Agent 首次 research-ready | 结论 | 前后一年内的基金新建仓（13F 公开日） |", "|---|---|---|---|"]
    names = {"agent-first": "Agent 先", "fund-first": "基金先", "no-fund": "没有基金新建仓"}
    for r in c:
        cell = "；".join(f"{e['fund']} {e['visible']}" for e in r.get("funds", [])) or "—"
        lines.append(f"| {r['ticker']} | {r['agent']} | {names[r['verdict']]} | {cell} |")
    lines += ["", "说明：门槛回测只有 10 个固定时点（每半年到一年一次），Agent 的\"首次\"最早只能落在这些时点上，比较对基金有利；"
              "Agent 先发现也不等于判断对。这一节主要说明两边是不是在看同一批公司：大多数 Agent 选中的 AI 医疗公司，专业生物医药基金在同期并没有新建仓。"]
    return "\n".join(lines) + "\n"


def main() -> None:
    import backtest_ledger as bl

    hist = json.loads(fh.STATE.read_text(encoding="utf-8"))
    funds = hist["events"]
    snaps = [gb.load_snapshot(d) for d in gb.DATES if gb.snapshot_path(d).exists()]
    picks = agent_picks(snaps)
    rule_tickers = {r["ticker"] for r in json.loads((ROOT / "state/order-rule-backtest.json").read_text(encoding="utf-8")).get("rows", [])}
    px = fh.prices(sorted({e["ticker"] for e in funds if e.get("ticker")} | {r["ticker"] for r in picks} | rule_tickers))
    score(picks, px)
    score(funds, px)
    ready = [r for r in picks if r["group"] == "research-ready"]
    # Added after the first results (2026-12-16), shown whatever it says: the order rule's in-range, growth-not-slowing
    # signals on today's covered companies since 2018 (strong survivorship). Descriptive only, not in the ledger.
    rule = [{"ticker": r["ticker"], "visible": r["date"], "group": "order-rule"} for r in
            json.loads((ROOT / "state/order-rule-backtest.json").read_text(encoding="utf-8")).get("rows", [])
            if r.get("filtered") and r.get("date", "") >= fh.START]
    score(rule, px)
    # The agent's real buy rule (gate + price range at each gate date), from scripts/gate_price_backtest.py.
    gp_path = ROOT / "state/gate-price-backtest.json"
    gated = [{"ticker": r["ticker"], "visible": r["visible"], "group": "gate+price"}
             for r in (json.loads(gp_path.read_text(encoding="utf-8")).get("picks", []) if gp_path.exists() else [])
             if r["group"] == "research-ready" and r.get("status") == "ok" and r.get("inRange")]
    score(gated, px)
    ov = overlap_groups(ready, funds, {(r["ticker"], r["visible"]) for r in gated})
    window = same_window(ready, funds)
    groups = {"research-ready": summary(ready), "watch": summary([r for r in picks if r["group"] == "watch"]),
              "screened": summary(picks), "funds": summary(funds), "orderRule": summary(rule), "gatePrice": summary(gated)}
    agent_rows = {"Agent 门槛 + 价格区间": groups["gatePrice"], "Agent research-ready": groups["research-ready"], "Agent watch": groups["watch"],
                  "Agent 筛到的全部公司": groups["screened"], "价格规则买入信号（事后补充）": groups["orderRule"]}
    table = league(funds, agent_rows)
    a_vals, w_vals = fh.values(ready), fh.values(window)
    p_value = bl.permutation_p(a_vals, w_vals)
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[2].strip(),
               "groups": groups, "interval": company_interval(ready), "sameWindow": summary(window),
               "test": {"p": None if p_value is None else round(p_value, 4), "agent": a_vals, "funds": w_vals},
               "league": table, "ranked": sum(1 for r in table if r.get("rank")),
               "agentRank": next((r.get("rank") for r in table if r["name"] == "Agent research-ready"), None),
               "year": {"Agent 门槛 + 价格区间": summary(gated, 252), "Agent research-ready": summary(ready, 252), "Agent watch": summary([r for r in picks if r["group"] == "watch"], 252),
                        "价格规则买入信号（事后补充）": summary(rule, 252), "同期基金新建仓": summary(window, 252), "全部基金新建仓": summary(funds, 252)},
               "overlap": {k: {"120": summary(v), "252": summary(v, 252)} for k, v in ov.items()},
               "overlapTest": {"p": bl.permutation_p(fh.values(ov["both"]), fh.values(ov["agentOnly"])),
                               "both": fh.values(ov["both"]), "agentOnly": fh.values(ov["agentOnly"])},
               "firstMover": first_mover(ready, funds), "live": live_record(ROOT / "state/daily-snapshots", funds, px),
               "picks": [{k: r.get(k) for k in ("ticker", "visible", "group", "outcomes", "drawdown")} for r in ready]}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({k: {x: v[x] for x in ("n", "median", "hit", "drawdown")} for k, v in groups.items()} |
                     {"sameWindow": {x: payload["sameWindow"][x] for x in ("n", "median", "hit", "drawdown")},
                      "p": payload["test"]["p"], "rank": [payload["agentRank"], payload["ranked"]], "interval": payload["interval"]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
