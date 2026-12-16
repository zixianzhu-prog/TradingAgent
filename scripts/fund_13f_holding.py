"""13F holding periods: after a specialist fund opens a position, how long does it hold, and did it make money?

The 13F track records score every new position over a fixed 120/252 trading days. This follows each position to the
quarter it disappears from the fund's 13F instead.

Method (pre-registered 2026-12-16, before reading the results; see docs/agent-memory.md):
- A holding: the same fund and issuer (first 6 characters of the CUSIP) in consecutive 13F filings (at most about a
  quarter apart), starting with a new position (at least 0.5% of the 13F book, the new-position rule) and ending at the
  last quarter it is still held. Exit is visible when the first 13F without it is filed. Still held in the latest 13F:
  open, marked at the latest close.
- Fund's estimated return: close at the end of the entry quarter to close at the end of the last quarter held (trades
  inside a quarter are invisible). Follower's return: first close after the entry 13F is public to first close after the
  exit 13F is public (what an outsider could copy). Both against XBI over the same dates.
- Per fund: holdings, median quarters held, share that made money (return above 0), share that beat XBI, median excess,
  and an estimated gain or loss in dollars (the 13F value at entry times the fund's estimated return; adds and trims are
  ignored). Entries in 2018-2022 and from 2023 apart. Descriptive only; the benchmark's qualification rule is unchanged.

    ai-fund-lab/.venv/bin/python -I scripts/fund_13f_holding.py
"""
from __future__ import annotations

import json
import statistics
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import fund_13f_history as fh  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/fund-13f-holding.json"
REPORT = ROOT / "outputs/fund-13f-holding.md"


def usd_factor(total: float) -> int:
    """13F values were in thousands of dollars until SEC's 2023 form change, but some filers already reported dollars
    (Casdin, mid-2019). A specialist fund's book is under $100B, i.e. under 1e8 when written in thousands."""
    return 1000 if total < 1e8 else 1


def episodes(stored: dict) -> list[dict]:
    out = []
    for fund, data in stored["funds"].items():
        periods = sorted(data["quarters"].items())
        open_ = {}
        for i, (p, q) in enumerate(periods):
            prev = periods[i - 1] if i else None
            contiguous = prev is not None and (date.fromisoformat(p) - date.fromisoformat(prev[0])).days <= 120
            if not contiguous:
                for ep in open_.values():   # a gap in filings: the holding cannot be followed; close it as unknown
                    ep["status"] = "gap"
                    out.append(ep)
                open_ = {}
            held = q["positions"]
            for k in list(open_):
                if k not in held:
                    ep = open_.pop(k)
                    ep.update({"status": "closed", "exitVisible": q["filed"], "exitPeriod": p})
                    out.append(ep)
            for k, ep in open_.items():
                ep["lastPeriod"], ep["quarters"] = p, ep["quarters"] + 1
                ep["maxWeight"] = max(ep["maxWeight"], held[k]["value"] / q["total"] if q["total"] else 0)
            if contiguous and q["total"]:
                for k, pos in held.items():
                    w = pos["value"] / q["total"]
                    if k not in open_ and k not in prev[1]["positions"] and w >= fh.MIN_WEIGHT:
                        open_[k] = {"fund": fund, "key": k, "issuer": pos["issuer"], "entryPeriod": p, "entryVisible": q["filed"],
                                    "lastPeriod": p, "quarters": 1, "entryWeight": round(w, 4), "maxWeight": w,
                                    "entryValueUsd": pos["value"] * usd_factor(q["total"])}
        for ep in open_.values():
            ep["status"] = "open"
            out.append(ep)
    return out


def close_on_or_before(series: dict, day: str, slack: int = 7) -> tuple[str, float] | None:
    d = max((x for x in series if x <= day), default=None)
    if d is None or (date.fromisoformat(day) - date.fromisoformat(d)).days > slack:
        return None
    return d, series[d]


def first_after(series: dict, day: str) -> tuple[str, float] | None:
    d = min((x for x in series if x > day), default=None)
    return (d, series[d]) if d else None


def returns(ep: dict, px: dict) -> None:
    series, xbi = px.get(ep.get("ticker") or "") or {}, px.get("XBI", {})
    if not series or not xbi:
        ep["priced"] = False
        return
    last_x = max(xbi)
    # Fund's estimate: each trade priced at the end of the quarter it happened in, so the buy at the entry quarter's end and
    # the sale at the end of the exit quarter (open holdings: the latest close). The pre-registered version priced the
    # sale at the last quarter still held, which makes every one-quarter holding exactly 0; it is kept as fundReturnPrereg.
    a = close_on_or_before(series, ep["entryPeriod"])
    xa = close_on_or_before(xbi, ep["entryPeriod"])
    if ep["status"] == "closed":
        b = close_on_or_before(series, ep["exitPeriod"]) or ((max(series), series[max(series)]) if max(series) < ep["exitPeriod"] else None)
        xb = close_on_or_before(xbi, b[0]) if b else None
        b0 = close_on_or_before(series, ep["lastPeriod"])
        if a and b0:
            ep["fundReturnPrereg"] = round(b0[1] / a[1] - 1, 4)
    else:
        b, xb = (max(series), series[max(series)]), (last_x, xbi[last_x])
    if a and b and xa and xb and b[0] >= a[0]:
        ep["fundReturn"] = round(b[1] / a[1] - 1, 4)
        ep["fundExcess"] = round(ep["fundReturn"] - (xb[1] / xa[1] - 1), 4)
        ep["pnlUsd"] = round(ep["entryValueUsd"] * ep["fundReturn"])
    # Follower: after the 13Fs are public.
    c = first_after(series, ep["entryVisible"])
    d = first_after(series, ep["exitVisible"]) if ep["status"] == "closed" else (max(series), series[max(series)])
    xc, xd = first_after(xbi, ep["entryVisible"]), (first_after(xbi, ep["exitVisible"]) if ep["status"] == "closed" else (last_x, xbi[last_x]))
    if ep["status"] == "closed" and d is None:   # stopped trading before the exit 13F: last close
        d = (max(series), series[max(series)])
    if c and d and xc and xd and d[0] >= c[0] and (date.fromisoformat(c[0]) - date.fromisoformat(ep["entryVisible"])).days <= 10:
        ep["followerReturn"] = round(d[1] / c[1] - 1, 4)
        ep["followerExcess"] = round(ep["followerReturn"] - (xd[1] / xc[1] - 1), 4)
    ep["priced"] = "fundReturn" in ep or "followerReturn" in ep


def summarize(rows: list[dict]) -> dict:
    fr = [r["fundReturn"] for r in rows if r.get("fundReturn") is not None]
    fx = [r["fundExcess"] for r in rows if r.get("fundExcess") is not None]
    lx = [r["followerExcess"] for r in rows if r.get("followerExcess") is not None]
    q = [r["quarters"] for r in rows]
    med = lambda v: round(statistics.median(v), 4) if v else None
    return {"holdings": len(rows), "priced": len(fr), "closed": sum(r["status"] == "closed" for r in rows),
            "open": sum(r["status"] == "open" for r in rows), "medianQuarters": med(q),
            "madeMoney": round(sum(x > 0 for x in fr) / len(fr), 3) if fr else None,
            "beatXbi": round(sum(x > 0 for x in fx) / len(fx), 3) if fx else None,
            "medianReturn": med(fr), "medianExcess": med(fx), "followerMedianExcess": med(lx), "followerN": len(lx),
            "followerBeatXbi": round(sum(x > 0 for x in lx) / len(lx), 3) if lx else None,
            "pnlUsd": round(sum(r.get("pnlUsd") or 0 for r in rows)),
            "pnlWinUsd": round(sum(r["pnlUsd"] for r in rows if (r.get("pnlUsd") or 0) > 0)),
            "pnlLossUsd": round(sum(r["pnlUsd"] for r in rows if (r.get("pnlUsd") or 0) < 0))}


def pct(x):
    return "—" if x is None else f"{x:+.1%}"


def rate(x):
    return "—" if x is None else f"{x:.0%}"


def money(x):
    return "—" if x is None else f"{x / 1e6:+,.0f}"


def render(p: dict) -> str:
    a = p["pooled"]["all"]
    lines = ["# 专业基金实际持有期：持有多久、赚还是赔", "", f"生成时间：{p['generatedAt']}", "", p["method"], "", "## 结论", "",
             f"- {a['holdings']} 段持有（已退出 {a['closed']}、仍持有 {a['open']}），有股价 {a['priced']} 段。持有季度中位数 {a['medianQuarters']}。",
             f"- 基金估计收益（季度末到季度末）：赚钱的 {rate(a['madeMoney'])}，跑赢 XBI 的 {rate(a['beatXbi'])}，收益中位数 {pct(a['medianReturn'])}，"
             f"超额中位数 {pct(a['medianExcess'])}。按建仓时持仓市值估算合计盈亏 {money(a['pnlUsd'])} 百万美元"
             f"（赚 {money(a['pnlWinUsd'])}、赔 {money(a['pnlLossUsd'])}）。",
             f"- 跟随者（13F 公开后买、退出 13F 公开后卖）：{a['followerN']} 段，超额中位数 {pct(a['followerMedianExcess'])}，跑赢 {rate(a['followerBeatXbi'])}。",
             "- 与预注册的差异：预注册把卖出价定在最后一个还持有的季度末，结果只持有一个季度的都恰好是 0（占已退出的约 27%），所以改为把卖出价定在卖出那个季度的季度末（和买入一样，都按交易发生那个季度的季度末计）；预注册版本仍保存在 fundReturnPrereg。另外，部分基金在 2023 年前已用美元申报（如 Casdin 2019 年中），单位按组合总额判断。",
             "- 局限：13F 只看到季度末持仓，季度内的买卖、加减仓都看不到；查不到股价的多是后来退市或被收购的公司（幸存者偏差）。", "",
             "## 两段时期", "", "| 建仓时期 | 持有段数 | 持有季度中位数 | 赚钱 | 跑赢 XBI | 超额中位数 | 跟随者超额中位数 | 估算盈亏（百万美元） |",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for k, label in (("2018-2022", "2018–2022"), ("2023+", "2023 起")):
        s = p["pooled"][k]
        lines.append(f"| {label} | {s['holdings']} | {s['medianQuarters']} | {rate(s['madeMoney'])} | {rate(s['beatXbi'])} | {pct(s['medianExcess'])} | "
                     f"{pct(s['followerMedianExcess'])} | {money(s['pnlUsd'])} |")
    lines += ["", "## 按持有时长（已退出的）", "", "| 持有时长 | 段数 | 赚钱 | 跑赢 XBI | 超额中位数 | 估算盈亏（百万美元） |", "|---|---:|---:|---:|---:|---:|"]
    names = {"1 quarter": "1 个季度", "2-3 quarters": "2–3 个季度", "4-7 quarters": "4–7 个季度", "8+ quarters": "8 个季度以上"}
    for k, v in p.get("byLength", {}).items():
        lines.append(f"| {names[k]} | {v['holdings']} | {rate(v['madeMoney'])} | {rate(v['beatXbi'])} | {pct(v['medianExcess'])} | {money(v['pnlUsd'])} |")
    ev = p.get("excludingViking") or {}
    bl = p.get("byLength", {})
    short, long_ = (bl.get("1 quarter") or {}).get("medianExcess"), (bl.get("8+ quarters") or {}).get("medianExcess")
    trend = ("持有越久，超额中位数越差：一个可能的原因是亏损的仓位拿着不卖，赚钱的仓位更早兑现或被收购。" if short is not None and long_ is not None and long_ < short
             else "持有越久，超额中位数越好；但有一部分是倒果为因：赚钱的仓位才会被一直拿着。")
    lines += ["", "说明：" + trend + "持有时长是事后才知道的，不能用来事先挑股票。",
              f"去掉 Viking（偏综合型、规模大）后，估算盈亏合计 {money(ev.get('pnlUsd'))} 百万美元。"]
    lines += ["", "## 每家基金", "", "| 基金 | 持有段数 | 仍持有 | 持有季度中位数 | 赚钱 | 跑赢 XBI | 超额中位数 | 跟随者超额中位数 | 估算盈亏（百万美元） |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for f, s in sorted(p["funds"].items(), key=lambda kv: -(kv[1]["pnlUsd"] or 0)):
        lines.append(f"| {f} | {s['holdings']} | {s['open']} | {s['medianQuarters']} | {rate(s['madeMoney'])} | {rate(s['beatXbi'])} | {pct(s['medianExcess'])} | "
                     f"{pct(s['followerMedianExcess'])} | {money(s['pnlUsd'])} |")
    lines += ["", "## 我们的 research-ready 公司：基金现在的持有", "", "| 公司 | 基金 | 建仓季度 | 已持有季度 | 建仓以来（基金估计） | 相对 XBI |", "|---|---|---|---:|---:|---:|"]
    for r in p["ourNames"]:
        lines.append(f"| {r['ticker']} | {r['fund']} | {r['entryPeriod']} | {r['quarters']} | {pct(r.get('fundReturn'))} | {pct(r.get('fundExcess'))} |")
    if not p["ourNames"]:
        lines.append("| — | 最新 13F 里没有基金从新建仓起持有 | | | | |")
    return "\n".join(lines) + "\n"


def main() -> None:
    stored = json.loads(fh.HOLDINGS.read_text(encoding="utf-8"))
    hist = json.loads(fh.STATE.read_text(encoding="utf-8"))
    tmap = hist.get("tickerMap") or {}
    eps = episodes(stored)
    for ep in eps:
        ep["ticker"] = tmap.get(ep["key"])
    eps = [e for e in eps if e["status"] != "gap"]
    px = fh.prices(sorted({e["ticker"] for e in eps if e.get("ticker")}))
    for ep in eps:
        returns(ep, px)
    parts = {"all": lambda e: True, "2018-2022": lambda e: e["entryPeriod"] < "2023-01-01", "2023+": lambda e: e["entryPeriod"] >= "2023-01-01"}
    buckets = {"1 quarter": (1, 1), "2-3 quarters": (2, 3), "4-7 quarters": (4, 7), "8+ quarters": (8, 999)}
    by_length = {k: summarize([e for e in eps if e["status"] == "closed" and lo <= e["quarters"] <= hi]) for k, (lo, hi) in buckets.items()}
    tickets = json.loads((ROOT / "state/order-tickets.json").read_text(encoding="utf-8")).get("tickets", [])
    ready = {t["ticker"] for t in tickets if t.get("serenityDecision") == "research-ready"}
    ours = sorted((e for e in eps if e["status"] == "open" and e.get("ticker") in ready), key=lambda e: (e["ticker"], e["entryPeriod"]))
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[2].strip(),
               "pooled": {k: summarize([e for e in eps if f(e)]) for k, f in parts.items()},
               "byLength": by_length, "excludingViking": summarize([e for e in eps if e["fund"] != "Viking Global Investors"]),
               "funds": {f: summarize([e for e in eps if e["fund"] == f]) for f in sorted({e["fund"] for e in eps})},
               "ourNames": [{k: e.get(k) for k in ("ticker", "fund", "entryPeriod", "quarters", "fundReturn", "fundExcess")} for e in ours],
               "episodes": [{k: e.get(k) for k in ("fund", "ticker", "issuer", "entryPeriod", "entryVisible", "lastPeriod", "exitVisible", "status",
                                                   "quarters", "entryWeight", "entryValueUsd", "fundReturn", "fundExcess", "followerReturn",
                                                   "followerExcess", "pnlUsd", "fundReturnPrereg")} for e in eps]}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["pooled"], ensure_ascii=False))


if __name__ == "__main__":
    main()
