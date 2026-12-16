"""Portfolio against portfolio: 13F clone portfolios of the specialist funds and the agent's gate + price portfolio.

Biotech pays through a few large winners, so judging anyone by the median single pick is unfair to everyone. This
compares whole portfolios an outsider could have run.

Method (pre-registered 2026-12-16, before reading the results; see docs/agent-memory.md):
- 13F clone: at the first close after each 13F is public, rebalance to the 13F's value weights (holdings with a price
  only, re-normalized; the covered share of 13F value is recorded) and hold until the next 13F is public. A stock that
  stops trading is held at its last close until the next rebalance. Composites: all 26 funds equal-weighted, and the
  five top funds equal-weighted.
- Agent: at each graded gate-backtest date, equal weights in the research-ready companies whose price was within the
  limit (v1, scripts/gate_price_backtest.py), bought at the first close after the date and held to the next date; with
  none, the portfolio holds XBI.
- From 2019-06-30 to the latest close. Annualized return, annualized excess over XBI, maximum drawdown, calendar-year
  returns, and profit concentration (the share of all positive contributions that came from the top 10% of stocks).
Descriptive only. Until the new quarterly gate dates are graded, the agent portfolio uses the graded dates.

    ai-fund-lab/.venv/bin/python -I scripts/fund_13f_clone.py
"""
from __future__ import annotations

import bisect
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import fund_13f_history as fh  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/fund-13f-clone.json"
REPORT = ROOT / "outputs/fund-13f-clone.md"
START = "2019-06-30"


class Prices:
    """Close on or before a day (stale after a stock stops trading), from sorted arrays."""

    def __init__(self, px: dict):
        self.days = {t: sorted(s) for t, s in px.items() if s}
        self.px = px

    def at(self, t: str, day: str, max_stale: int | None = None) -> float | None:
        ds = self.days.get(t)
        if not ds:
            return None
        i = bisect.bisect_right(ds, day) - 1
        if i < 0:
            return None
        if max_stale is not None and (date.fromisoformat(day) - date.fromisoformat(ds[i])).days > max_stale:
            return None
        return self.px[t][ds[i]]


def simulate(schedule: list[tuple[str, dict[str, float]]], prices: Prices, calendar: list[str]) -> dict:
    """schedule: [(rebalance day, {ticker: weight})] sorted; NAV on every calendar day from the first rebalance."""
    nav, out, contrib = 1.0, {}, {}
    for i, (day, weights) in enumerate(schedule):
        end = schedule[i + 1][0] if i + 1 < len(schedule) else calendar[-1]
        base = {t: prices.at(t, day, 7) for t in weights}
        w = {t: v for t, v in weights.items() if base.get(t)}
        total = sum(w.values())
        if not total:
            continue
        w = {t: v / total for t, v in w.items()}
        lo, hi = bisect.bisect_left(calendar, day), bisect.bisect_right(calendar, end)
        start_nav = nav
        for d in calendar[lo:hi]:
            nav = start_nav * sum(wt * prices.at(t, d) / base[t] for t, wt in w.items())
            out[d] = nav
        for t, wt in w.items():
            contrib[t] = contrib.get(t, 0.0) + start_nav * wt * (prices.at(t, end) / base[t] - 1)
    return {"nav": out, "contrib": contrib}


def metrics(nav: dict[str, float], xbi: dict[str, float]) -> dict:
    days = sorted(nav)
    if len(days) < 2:
        return {}
    years = (date.fromisoformat(days[-1]) - date.fromisoformat(days[0])).days / 365.25
    total = nav[days[-1]] / nav[days[0]]
    xb = xbi[max(d for d in xbi if d <= days[-1])] / xbi[max(d for d in xbi if d <= days[0])]
    peak, mdd = 0.0, 0.0
    for d in days:
        peak = max(peak, nav[d])
        mdd = min(mdd, nav[d] / peak - 1)
    by_year = {}
    for y in sorted({d[:4] for d in days}):
        ds = [d for d in days if d[:4] == y]
        prev = [d for d in days if d[:4] < y]
        a = nav[prev[-1]] if prev else nav[ds[0]]
        xa = xbi[max(d for d in xbi if d <= (prev[-1] if prev else ds[0]))]
        by_year[y] = {"return": round(nav[ds[-1]] / a - 1, 4), "xbi": round(xbi[max(d for d in xbi if d <= ds[-1])] / xa - 1, 4)}
    cagr, xcagr = total ** (1 / years) - 1, xb ** (1 / years) - 1
    return {"from": days[0], "to": days[-1], "cagr": round(cagr, 4), "xbiCagr": round(xcagr, 4), "excessCagr": round(cagr - xcagr, 4),
            "maxDrawdown": round(mdd, 4), "total": round(total - 1, 4), "byYear": by_year}


def concentration(contrib: dict[str, float], top: float = 0.10) -> dict:
    pos = sorted((v for v in contrib.values() if v > 0), reverse=True)
    if not pos:
        return {"stocks": len(contrib), "topShare": None}
    k = max(1, round(len(contrib) * top))
    return {"stocks": len(contrib), "topShare": round(sum(pos[:k]) / sum(pos), 3),
            "netFromAll": round(sum(contrib.values()), 4), "netWithoutTop": round(sum(contrib.values()) - sum(pos[:k]), 4)}


def fund_schedules(stored: dict, tmap: dict, calendar: list[str], prices: Prices) -> tuple[dict, dict]:
    schedules, coverage = {}, {}
    for fund, data in stored["funds"].items():
        rows, cov = [], []
        filings = sorted(data["quarters"].items(), key=lambda kv: kv[1]["filed"])
        for p, q in filings:
            if not q["total"]:
                continue
            i = bisect.bisect_right(calendar, q["filed"])
            if i >= len(calendar):
                continue
            day = calendar[i]
            w = {}
            for k, pos in q["positions"].items():
                t = tmap.get(k)
                if t and pos["value"] > 0 and prices.at(t, day, 7):
                    w[t] = w.get(t, 0.0) + pos["value"]
            share = sum(w.values()) / q["total"]
            if w:
                rows.append((day, w))
                cov.append(share)
        # Start: the book public on START, then every later filing.
        before = [r for r in rows if r[0] <= START]
        later = [r for r in rows if r[0] > START]
        if before:
            first = bisect.bisect_right(calendar, START)
            later = [(calendar[first], before[-1][1])] + later
        if later:
            schedules[fund] = later
            coverage[fund] = round(sum(cov) / len(cov), 3) if cov else None
    return schedules, coverage


def agent_schedule(calendar: list[str]) -> list[tuple[str, dict[str, float]]]:
    gp = json.loads((ROOT / "state/gate-price-backtest.json").read_text(encoding="utf-8"))
    dates = sorted({r["visible"] for r in gp["picks"] if r.get("status") == "ok"})
    out = []
    for d in dates:
        picks = sorted({r["ticker"] for r in gp["picks"] if r["visible"] == d and r["group"] == "research-ready" and r.get("status") == "ok" and r.get("inRange")})
        i = bisect.bisect_right(calendar, d)
        if i < len(calendar):
            out.append((calendar[i], {t: 1.0 for t in picks} if picks else {"XBI": 1.0}))
    first = bisect.bisect_right(calendar, START)
    before = [r for r in out if r[0] <= calendar[first]]
    later = [r for r in out if r[0] > calendar[first]]
    return ([(calendar[first], before[-1][1])] if before else [(calendar[first], {"XBI": 1.0})]) + later


def composite(navs: list[dict[str, float]], calendar: list[str]) -> dict[str, float]:
    """Equal weight across portfolios, rebalanced daily: the mean of their daily returns."""
    out, level = {}, 1.0
    for a, b in zip(calendar, calendar[1:]):
        rets = [n[b] / n[a] - 1 for n in navs if a in n and b in n]
        if rets:
            level *= 1 + sum(rets) / len(rets)
            out[b] = level
    return out


def pct(x):
    return "—" if x is None else f"{x:+.1%}"


def render(p: dict) -> str:
    lines = ["# 组合对组合：13F 照抄组合 vs Agent 组合", "", f"生成时间：{p['generatedAt']}", "", p["method"], "", "## 总表", "",
             f"期间 {p['from']} 至 {p['to']}。XBI 年化 {pct(p['xbiCagr'])}。", "",
             "| 组合 | 年化收益 | 相对 XBI 年化 | 最大回撤 | 累计 | 利润集中度（前 10% 股票占正贡献） | 13F 市值覆盖 |", "|---|---:|---:|---:|---:|---:|---:|"]
    for r in p["table"]:
        name = f"**{r['name']}**" if r["kind"] != "fund" else r["name"]
        lines.append(f"| {name} | {pct(r['cagr'])} | {pct(r['excessCagr'])} | {pct(r['maxDrawdown'])} | {pct(r['total'])} | "
                     f"{'—' if r.get('topShare') is None else format(r['topShare'], '.0%')} | {'—' if r.get('coverage') is None else format(r['coverage'], '.0%')} |")
    years = sorted({y for r in p["table"] if r["kind"] != "fund" for y in r["byYear"]})
    lines += ["", "## 逐年", "", "| 组合 | " + " | ".join(years) + " |", "|---|" + "---:|" * len(years)]
    for r in [x for x in p["table"] if x["kind"] != "fund"] + [{"name": "XBI", "byYear": {y: {"return": v["xbi"]} for y, v in p["xbiByYear"].items()}}]:
        lines.append(f"| {r['name']} | " + " | ".join(pct((r['byYear'].get(y) or {}).get('return')) for y in years) + " |")
    wo = p.get("agentWithoutBest") or {}
    lines += ["", "## Agent 组合的持仓和稳健性", "", "| 调仓日 | 持仓（没有符合的就持有 XBI） |", "|---|---|"]
    lines += [f"| {h['date']} | {'、'.join(h['tickers'])} |" for h in p.get("agentHoldings", [])]
    lines += ["", f"去掉贡献最大的一只（{wo.get('removed')}）后：年化 {pct(wo.get('cagr'))}，相对 XBI {pct(wo.get('excessCagr'))}，最大回撤 {pct(wo.get('maxDrawdown'))}。"
              "早期每个时点只有 0–1 家符合条件，组合等于押单只股票，结果很大程度上取决于运气；新增的季度时点打分完成后持仓会更分散。"]
    lines += ["", "说明：Agent 组合用的是门槛回测已打分的时点（" + "、".join(p["agentDates"]) + "），每个时点等权买入当时 research-ready 且在限价以内的公司；"
              "门槛回测有前视偏差，Agent 一行偏乐观。13F 照抄组合只含查得到股价的持仓，看不到私募、期权和做空。"]
    return "\n".join(lines) + "\n"


def main() -> None:
    stored = json.loads(fh.HOLDINGS.read_text(encoding="utf-8"))
    tmap = json.loads(fh.STATE.read_text(encoding="utf-8")).get("tickerMap") or {}
    gp = json.loads((ROOT / "state/gate-price-backtest.json").read_text(encoding="utf-8"))
    agent_tickers = {r["ticker"] for r in gp["picks"]}
    raw = fh.prices(sorted(set(tmap.values()) | agent_tickers))
    xbi = raw["XBI"]
    calendar = sorted(d for d in xbi if d >= "2018-01-01")
    prices = Prices(raw)
    schedules, coverage = fund_schedules(stored, tmap, calendar, prices)
    fund_navs, table = {}, []
    for fund, sched in sorted(schedules.items()):
        sim = simulate(sched, prices, calendar)
        fund_navs[fund] = sim["nav"]
        table.append({"name": fund, "kind": "fund", **metrics(sim["nav"], xbi), **concentration(sim["contrib"]), "coverage": coverage.get(fund)})
    comp_all = composite(list(fund_navs.values()), [d for d in calendar if d >= START])
    comp_top = composite([fund_navs[f] for f in fh.TOP5 if f in fund_navs], [d for d in calendar if d >= START])
    sched = agent_schedule(calendar)
    agent = simulate(sched, prices, calendar)
    # Robustness: the same portfolio without its single best contributor (XBI where nothing else is left).
    best = max(agent["contrib"], key=agent["contrib"].get) if agent["contrib"] else None
    sched_wo = [(d, ({t: w for t, w in ws.items() if t != best} or {"XBI": 1.0})) for d, ws in sched]
    agent_wo = simulate(sched_wo, prices, calendar)
    table += [{"name": "26 家专业基金等权", "kind": "composite", **metrics(comp_all, xbi)},
              {"name": "五家顶级基金等权", "kind": "composite", **metrics(comp_top, xbi)},
              {"name": "Agent 门槛 + 价格区间组合", "kind": "agent", **metrics(agent["nav"], xbi), **concentration(agent["contrib"])}]
    table.sort(key=lambda r: -(r.get("cagr") or -9))
    agent_m = next(r for r in table if r["kind"] == "agent")
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[2].strip(),
               "from": agent_m.get("from"), "to": agent_m.get("to"), "xbiCagr": agent_m.get("xbiCagr"),
               "xbiByYear": {y: {"xbi": v["xbi"]} for y, v in agent_m.get("byYear", {}).items()},
               "agentDates": sorted({r["visible"] for r in gp["picks"] if r.get("status") == "ok"}),
               "table": table, "agentHoldings": [{"date": d, "tickers": sorted(ws)} for d, ws in sched],
               "agentWithoutBest": {"removed": best, **metrics(agent_wo["nav"], xbi)}, "agentRank": next(i for i, r in enumerate(table, 1) if r["kind"] == "agent"),
               "agentContrib": dict(sorted(((t, round(v, 4)) for t, v in agent["contrib"].items()), key=lambda kv: -kv[1]))}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps([(r["name"], r.get("cagr"), r.get("excessCagr"), r.get("maxDrawdown"), r.get("topShare")) for r in table], ensure_ascii=False))


if __name__ == "__main__":
    main()
