"""Did the Serenity gates pick better companies? Returns after each historical grading date (gate_backtest_grade.py).

Groups: research-ready, watch, reject, and not-AI-medicine (the screen found them, the AI check did not admit them),
pooled over the three dates. For each 1/2/3-year horizon: the stock's return minus XBI's over the same dates, the
share that beat XBI, and the median. Companies whose price history is missing (often delisted or acquired; Yahoo keeps
no history for many of them) are counted per group, not silently dropped, because leaving them out flatters the
result. Fewer than 30 in a group: shown, marked "样本不足". No model calls.

    ai-fund-lab/.venv/bin/python scripts/gate_backtest_report.py
"""
from __future__ import annotations

import json
import random
import statistics
from datetime import date, datetime, timezone
from pathlib import Path

import gate_backtest as gb

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "state/gate-backtest-results.json"
REPORT = ROOT / "outputs/gate-backtest.md"
GROUPS = ("research-ready", "watch", "reject", "not-ai-medicine", "non-medical-ai")
HORIZONS = (1, 2, 3)
MIN_SAMPLE = 30


LOOKAHEAD = "前视偏差提醒：摘录引文的模型训练时可能已经知道这些公司后来的结果（参考 Look-Ahead-Bench, arXiv 2601.13770）。这里模型只摘录当时文件里的原文，引文逐字核对、由代码按规则判分，模型不打分，所以影响比让模型直接判断小，但不能完全排除：例如模型可能更倾向于摘录后来被证明重要的句子。"


def closes(tickers: list[str], start: str) -> dict[str, dict[str, float]]:
    import yfinance as yf
    frame = yf.download(sorted(set(tickers)), start=start, auto_adjust=True, progress=False, group_by="ticker", threads=True)
    out = {}
    for t in set(tickers):
        try:
            sub = (frame[t] if getattr(frame.columns, "nlevels", 1) > 1 else frame)["Close"].dropna()
        except KeyError:
            continue
        if len(sub):
            out[t] = {str(d.date()): float(v) for d, v in sub.items()}
    return out


def excess(series: dict, xbi: dict, start: str, years: int, today: str) -> tuple[str, float | None]:
    """('ok', excess) | ('no-price', None) | ('not-yet', None) | ('ended', excess to the last close)."""
    end = date.fromisoformat(start).replace(year=date.fromisoformat(start).year + years).isoformat()
    if end > today:
        return "not-yet", None
    base = max((d for d in xbi if d <= start), default=None)
    target = min((d for d in xbi if d >= end), default=None)
    if not series or base is None or target is None:
        return "no-price", None
    s_base = max((d for d in series if d <= start), default=None)
    if s_base is None or (start > s_base and (date.fromisoformat(start) - date.fromisoformat(s_base)).days > 7):
        return "no-price", None
    if target in series:
        return "ok", series[target] / series[s_base] - xbi[target] / xbi[base]
    last = max((d for d in series if d <= target), default=None)
    # Trading stopped before the horizon (delisted, acquired, bankrupt): carried at the last close, marked.
    return "ended", series[last] / series[s_base] - xbi[target] / xbi[base]


def bootstrap_difference(ready: list[dict], watch: list[dict]) -> dict:
    """Median gap with a 90% interval. The same company shows up at several dates, so whole companies are
    resampled (a row-level bootstrap treats 83 rows from 28 companies as 83 independent bets)."""
    def by_company(rows):
        out = {}
        for r in rows:
            out.setdefault(r["ticker"], []).append(r["excess"])
        return out
    if not ready or not watch:
        return {"difference": None, "interval90": None}
    difference = statistics.median(r["excess"] for r in ready) - statistics.median(r["excess"] for r in watch)
    rc, wc = by_company(ready), by_company(watch)
    interval = None
    if len(rc) >= 10 and len(wc) >= 10:
        rng = random.Random(17)
        rk, wk = list(rc), list(wc)
        draws = sorted(statistics.median([x for k in rng.choices(rk, k=len(rk)) for x in rc[k]]) -
                       statistics.median([x for k in rng.choices(wk, k=len(wk)) for x in wc[k]]) for _ in range(2000))
        interval = [round(draws[99], 4), round(draws[1899], 4)]
    return {"difference": round(difference, 4), "interval90": interval, "companies": [len(rc), len(wc)]}


def evaluate(snapshots: list[dict], prices: dict, today: str, delisted: dict | None = None) -> dict:
    xbi = prices.get("XBI", {})
    out = {}
    for years in HORIZONS:
        groups = {g: {"rows": [], "noPrice": [], "notYet": 0} for g in GROUPS}
        for snap in snapshots:
            for c in snap["companies"]:
                g = (c.get("gates") or {}).get("decision")
                # AI companies outside health care (NVIDIA, Matterport, TuSimple ...) entered through the AI phrases; they
                # are no control for AI-medicine and are kept apart. The benchmark is XBI.
                if g == "not-ai-medicine" and ((c.get("gates") or {}).get("ai") or {}).get("use") == "other":
                    g = "non-medical-ai"
                if g not in groups:
                    continue
                series = prices.get(c["ticker"], {})
                kind, x = excess(series, xbi, snap["as_of"], years, today)
                outcome = (delisted or {}).get(c["ticker"], {})
                end = date.fromisoformat(snap["as_of"]).replace(year=date.fromisoformat(snap["as_of"]).year + years).isoformat()
                exit_date, exit_price = outcome.get("date"), outcome.get("price")
                if kind == "ended" and outcome.get("kind") == "unknown":
                    kind, x = "no-price", None
                if (kind in ("no-price", "ended") and outcome.get("kind") in ("acquired", "bankrupt", "delisted")
                        and exit_price is not None and exit_date and snap["as_of"] < exit_date <= end):
                    base = max((d for d in series if d <= snap["as_of"]), default=None)
                    xb = max((d for d in xbi if d <= snap["as_of"]), default=None)
                    xt = min((d for d in xbi if d >= end), default=None)
                    if base and xb and xt and (date.fromisoformat(snap["as_of"]) - date.fromisoformat(base)).days <= 7 and series[base] > 0:
                        kind, x = "estimated", exit_price / series[base] - xbi[xt] / xbi[xb]
                if kind == "not-yet":
                    groups[g]["notYet"] += 1
                elif kind == "no-price":
                    groups[g]["noPrice"].append(f"{c['ticker']}@{snap['as_of'][:4]}")
                else:
                    groups[g]["rows"].append({"ticker": c["ticker"], "asOf": snap["as_of"], "excess": round(x, 4), "ended": kind in ("ended", "estimated"), "filingEstimate": kind == "estimated", "aiLabel": ((c.get("gates") or {}).get("ai") or {}).get("verdict")})
        summary = {}
        for g, v in groups.items():
            xs = [r["excess"] for r in v["rows"]]
            summary[g] = {"n": len(xs), "noPrice": v["noPrice"], "notYet": v["notYet"],
                          "status": "样本不足" if len(xs) < MIN_SAMPLE else "足够",
                          "meanExcess": round(statistics.mean(xs), 4) if xs else None,
                          "medianExcess": round(statistics.median(xs), 4) if xs else None,
                          "beatXbi": round(sum(x > 0 for x in xs) / len(xs), 3) if xs else None,
                          "ended": sum(r["ended"] for r in v["rows"]), "rows": v["rows"]}
        out[str(years)] = summary
    return out


def robustness(snapshots: list[dict], prices: dict, today: str, delisted: dict | None = None) -> dict:
    by_date = {s["as_of"]: evaluate([s], prices, today, delisted) for s in snapshots}
    by_ai = {}
    for label in ("core", "feature"):
        subset = [{**s, "companies": [c for c in s["companies"] if
                  ((c.get("gates") or {}).get("ai") or {}).get("verdict") == label]} for s in snapshots]
        by_ai[label] = evaluate(subset, prices, today, delisted)
    pooled = evaluate(snapshots, prices, today, delisted)
    intervals = {y: bootstrap_difference(groups["research-ready"]["rows"], groups["watch"]["rows"])
                 for y, groups in pooled.items()}
    return {"byDate": by_date, "byAi": by_ai, "bootstrap": intervals}


def render(payload: dict) -> str:
    zh = {"research-ready": "research-ready", "watch": "watch", "reject": "reject", "not-ai-medicine": "医疗公司但 AI 不是自家产品",
          "non-medical-ai": "非医疗的 AI 公司（不作对照）"}
    pct = lambda x: "—" if x is None else f"{x:+.0%}"
    lines = ["# Serenity 门槛历史回测", "", f"生成：{payload['generatedAt']}。时点：{'、'.join(payload['dates'])}；只用当时已提交的 10-K/10-Q。",
             "", payload["method"], "", LOOKAHEAD, "",
             "| 期限 | 组别 | 样本 | 平均超额（对 XBI） | 中位数超额 | 跑赢 XBI 比例 | 中途停止交易 | 缺行情 | 未到期 | 判断 |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    for years, groups in payload["horizons"].items():
        for g, s in groups.items():
            beat = "—" if s["beatXbi"] is None else f"{s['beatXbi']:.0%}"
            lines.append(f"| {years} 年 | {zh[g]} | {s['n']} | {pct(s['meanExcess'])} | {pct(s['medianExcess'])} | {beat} | "
                         f"{s['ended']} | {len(s['noPrice'])} | {s['notYet']} | {s['status']} |")
    robust = payload.get("robustness", {})
    for heading, sections in (("分时点", robust.get("byDate", {})), ("AI 标签", robust.get("byAi", {}))):
        for name, horizons in sections.items():
            lines += ["", f"### {heading}：{name}", "", "| 期限 | 组别 | 样本 | 中位数超额 | 缺行情 |", "|---|---|---:|---:|---:|"]
            for years, groups in horizons.items():
                for g, s in groups.items():
                    lines.append(f"| {years} 年 | {zh[g]} | {s['n']} | {pct(s['medianExcess'])} | {len(s['noPrice'])} |")
    for years, groups in payload["horizons"].items():
        estimated = [f"{r['ticker']}@{r['asOf'][:4]}" for s in groups.values() for r in s['rows'] if r.get('filingEstimate')]
        if estimated:
            lines += ["", f"{years} 年按退市结局估算：" + "、".join(estimated)]
    missing = sorted({x for groups in payload["horizons"].values() for s in groups.values() for x in s["noPrice"]})
    if missing:
        lines += ["", "缺行情（多为后来退市或被收购，雅虎不保留其历史价格；没有算进收益）：" + "、".join(missing)]
    lines += ["", "基准是 XBI（每个数都是相对 XBI 的超额）。平均数会被个别大涨股拉高，先看中位数。",
              "", "同一家公司会在多个时点出现，所以区间按公司整体重抽样，不把同一家公司的多行当作独立样本。",
              "", "说明：样本少于 30 的组只能看方向，不能下结论。治理门槛没有按历史判分；反方门槛没有当时的估值模型，估值一项按已检验处理。"]
    comparisons = robust.get("bootstrap", {})
    conclusions = []
    for years, result in comparisons.items():
        diff, interval = result["difference"], result["interval90"]
        if diff is None:
            conclusions.append(f"{years} 年数据不足以比较中位数")
        elif interval is None:
            conclusions.append(f"{years} 年 research-ready 中位数比 watch 高 {diff * 100:+.1f} 个百分点，样本不足 10，不给区间")
        else:
            crosses = "跨 0" if interval[0] <= 0 <= interval[1] else "不跨 0"
            conclusions.append(f"{years} 年 research-ready 中位数比 watch 高 {diff * 100:+.1f} 个百分点，90% 区间 [{interval[0]*100:.1f}, {interval[1]*100:.1f}]（按公司重抽样），{crosses}")
    if conclusions:
        lines.insert(2, "；".join(conclusions) + "。")
    return "\n".join(lines) + "\n"


def main() -> None:
    snaps = [gb.load_snapshot(d) for d in gb.DATES if gb.snapshot_path(d).exists()]
    tickers = [c["ticker"] for s in snaps for c in s["companies"]] + ["XBI"]
    prices = closes(tickers, min(s["as_of"] for s in snaps)[:4] + "-01-01")
    today = date.today().isoformat()
    delisted_path = ROOT / "state/gate-backtest/delisted-prices.json"
    delisted = json.loads(delisted_path.read_text(encoding="utf-8")) if delisted_path.exists() else {}
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "dates": [s["as_of"] for s in snaps],
               "method": __doc__.split("\n\n")[1].strip(), "horizons": evaluate(snaps, prices, today, delisted),
               "robustness": robustness(snaps, prices, today, delisted)}
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({y: {g: (s["n"], s["meanExcess"], len(s["noPrice"])) for g, s in v.items()} for y, v in payload["horizons"].items()}))


if __name__ == "__main__":
    main()
