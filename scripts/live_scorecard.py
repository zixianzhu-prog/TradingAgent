"""Live scorecard: the agent's frozen daily tickets against XBI and the specialist funds, with no hindsight.

Every ticket is frozen in state/daily-snapshots/ the day it is issued. This page only reads those snapshots:
  * Agent picks: each company from the first day it appeared as a paper buy or starter, bought at the next close.
  * Control (pre-registered 2026-12-20): each company from the first day it appeared as "wait" (never a buy before).
  * AI-medicine pool (pre-registered 2026-12-31): each company from the first day it passed the candidate filter, picks
    included, the live version of the backtest's candidate pool. Compared only with picks first visible on or after
    the pool's first snapshot, so both groups cover the same days: picks minus pool is the selection part.
  * Funds: 13F new positions (state/fund-13f-history.json) made public since FUND_START, bought at the
    next close after the 13F went public.
All measured to the latest close as excess return over XBI over the same days. Figures are interim until 120
trading days; the pre-registered reading is at 120 trading days with at least 15 picks in each group.
"""
from __future__ import annotations

import json
import statistics
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

ROOT = Path(__file__).resolve().parents[1]
SNAPS = ROOT / "state/daily-snapshots"
FUNDS = ROOT / "state/fund-13f-history.json"
PAPER = ROOT / "state/paper-portfolio.json"
OUT_JSON = ROOT / "state/live-scorecard.json"
OUT_MD = ROOT / "outputs/live-scorecard.md"
HORIZON, MIN_N = 120, 15
FUND_START = "2026-11-01"  # same as agent_vs_funds.live_record: the latest 13Fs public when the snapshots began
ACTION_ZH = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待"}


def first_days(snap_dir: Path = SNAPS) -> tuple[dict, dict, dict, str | None]:
    picks, waits, latest, start = {}, {}, {}, None
    for path in sorted(snap_dir.glob("*.json")):
        try:
            snap = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        d = snap.get("date") or path.stem
        start = start or d
        for t, x in (snap.get("tickets") or {}).items():
            a = x.get("action")
            if a in ("buy", "starter") and t not in picks:
                picks[t] = {"ticker": t, "visible": d, "action": a, "limit": x.get("limit")}
            if a == "wait" and t not in waits:
                waits[t] = {"ticker": t, "visible": d, "action": a, "limit": x.get("limit")}
            latest[t] = a
    waits = {t: r for t, r in waits.items() if t not in picks}  # as pre-registered 2026-12-20 (agent_vs_funds.live_record)
    return picks, waits, latest, start


def first_pool_days(snap_dir: Path = SNAPS) -> dict:
    pool = {}
    for path in sorted(snap_dir.glob("*.json")):
        try:
            snap = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        for t in snap.get("pool") or []:
            pool.setdefault(t, {"ticker": t, "visible": snap.get("date") or path.stem, "action": "pool", "limit": None})
    return pool


def measure(row: dict, series: dict, xbi: dict) -> dict:
    xdays = sorted(d for d in xbi if d > row["visible"])
    if not series or not xdays:
        return {}
    entry = next((d for d in sorted(series) if d >= xdays[0]), None)
    if not entry or entry not in xbi:
        return {}
    last = max(d for d in series if d in xbi)
    if last <= entry:
        return {"entry": entry, "sessions": 0}
    r = series[last] / series[entry] - 1
    x = xbi[last] / xbi[entry] - 1
    return {"entry": entry, "entryPrice": series[entry], "last": last, "lastPrice": series[last],
            "ret": round(r, 4), "xbi": round(x, 4), "excess": round(r - x, 4),
            "sessions": len([d for d in xdays if entry <= d <= last]) - 1}


def summary(rows: list[dict]) -> dict:
    v = [r["excess"] for r in rows if r.get("excess") is not None]
    return {"n": len(v), "median": round(statistics.median(v), 4) if v else None,
            "hit": round(sum(x > 0 for x in v) / len(v), 3) if v else None,
            "matured": sum(1 for r in rows if (r.get("sessions") or 0) >= HORIZON)}


def build(px: dict, funds: list[dict], picks: dict, waits: dict, latest: dict, start: str | None, paper: dict | None,
          pool: dict | None = None) -> dict:
    xbi = px.get("XBI", {})
    rows = [{**r, "now": latest.get(r["ticker"]), **measure(r, px.get(r["ticker"], {}), xbi)}
            for r in sorted(picks.values(), key=lambda r: (r["visible"], r["ticker"]))]
    wrows = [{**r, "now": latest.get(r["ticker"]), **measure(r, px.get(r["ticker"], {}), xbi)}
             for r in sorted(waits.values(), key=lambda r: (r["visible"], r["ticker"]))]
    frows = [{**e, **measure(e, px.get(e["ticker"], {}), xbi)} for e in funds if e["visible"] >= FUND_START and e.get("ticker")]
    out = {"generatedAt": datetime.now(timezone.utc).isoformat(), "since": start, "horizon": HORIZON, "minN": MIN_N,
           "agent": summary(rows), "waits": summary(wrows), "funds": summary(frows),
           "picks": rows, "waitRows": wrows, "fundCount": len(frows)}
    if pool:
        pstart = min(r["visible"] for r in pool.values())
        prow = [{**r, "now": latest.get(r["ticker"]), **measure(r, px.get(r["ticker"], {}), xbi)}
                for r in sorted(pool.values(), key=lambda r: (r["visible"], r["ticker"]))]
        same = [r for r in rows if r["visible"] >= pstart]
        a, p = summary(same), summary(prow)
        out["pool"] = {"since": pstart, **p, "agentSamePeriod": a,
                       "selection": round(a["median"] - p["median"], 4) if a["median"] is not None and p["median"] is not None else None}
        out["poolRows"] = prow
    if paper:
        out["paper"] = {k: paper.get(k) for k in ("status", "excessXbi", "minimumSessions")}
        out["paper"]["sessions"] = (paper.get("agent") or {}).get("sessions")
    return out


def fetch_prices(tickers: list[str], start: str) -> dict:
    import yfinance as yf

    frame = yf.download(sorted(set(tickers) | {"XBI"}), start=start, auto_adjust=True, progress=False, group_by="ticker", threads=True)
    out = {}
    for t in sorted(set(tickers) | {"XBI"}):
        try:
            s = frame[t]["Close"].dropna()
        except Exception:
            continue
        out[t] = {d.strftime("%Y-%m-%d"): round(float(v), 4) for d, v in s.items()}
    return out


def pct(x) -> str:
    return "—" if x is None else f"{x * 100:+.1f}%"


def render(o: dict) -> str:
    a, w, f = o["agent"], o["waits"], o["funds"]
    lines = ["# 真实成绩单（每日冻结的单子，没有事后选择）", "",
             f"生成时间：{o['generatedAt'][:10]}。单子从 {o['since']} 起每天冻结在 state/daily-snapshots/，这里只读快照：每家公司从第一次出现"
             "模拟买入或试探仓的下一个收盘价起算，到最新收盘价，相对 XBI 同期的超额。对照组：第一次出现\"等待\"的公司。"
             f"基金：{FUND_START} 以来公开的专业基金 13F 新建仓（快照开始时能看到的最新一批），从 13F 公开后的下一个收盘价起算。"
             "全部是纸面模拟，没有真实下单。", "",
             f"预注册的读法：满 {o['horizon']} 个交易日、每组至少 {o['minN']} 个成熟样本时再比较；在此之前只是中途数字，不下结论。", "",
             "| 组 | 公司数 | 至今中位数（相对 XBI） | 跑赢 XBI | 满 120 日 |", "| --- | ---: | ---: | ---: | ---: |",
             f"| Agent 模拟买入/试探仓 | {a['n']} | {pct(a['median'])} | {pct(a['hit'])[1:] if a['hit'] is not None else '—'} | {a['matured']} |",
             f"| 对照：等待中的公司 | {w['n']} | {pct(w['median'])} | {pct(w['hit'])[1:] if w['hit'] is not None else '—'} | {w['matured']} |",
             f"| 专业基金同期新建仓 | {f['n']} | {pct(f['median'])} | {pct(f['hit'])[1:] if f['hit'] is not None else '—'} | {f['matured']} |", ""]
    if o.get("pool"):
        p, s = o["pool"], o["pool"]["agentSamePeriod"]
        lines += [f"AI 医疗候选池对照（{p['since']} 起，预注册于 2026-12-31）：每家通过候选过滤器的公司从第一次出现的下一个收盘价起算，"
                  f"共 {p['n']} 家，至今中位数相对 XBI {pct(p['median'])}；同期第一次出现的 Agent 买入/试探仓 {s['n']} 家，{pct(s['median'])}；"
                  f"差值（选股部分）{pct(p.get('selection'))}。满 120 个交易日、两组各至少 {o['minN']} 个成熟样本再读。", ""]
    if o.get("paper") and o["paper"].get("excessXbi") is not None:
        p = o["paper"]
        lines += [f"纸面组合（按限价单成交、含止盈规则）：相对 XBI {pct(p['excessXbi'])}，状态：{p.get('status')}。", ""]
    lines += ["## 逐家", "", "| 公司 | 首次出现 | 动作 | 现在 | 买入价 | 最新价 | 收益 | XBI | 超额 | 交易日 |",
              "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for r in o["picks"]:
        lines.append(f"| {r['ticker']} | {r['visible']} | {ACTION_ZH.get(r['action'], r['action'])} | {ACTION_ZH.get(r.get('now'), r.get('now') or '—')} | "
                     f"{r.get('entryPrice', '—')} | {r.get('lastPrice', '—')} | {pct(r.get('ret'))} | {pct(r.get('xbi'))} | {pct(r.get('excess'))} | {r.get('sessions', '—')} |")
    lines += ["", "## 对照：等待中的公司", "", "| 公司 | 首次出现 | 现在 | 超额 | 交易日 |", "| --- | --- | --- | ---: | ---: |"]
    for r in o["waitRows"]:
        lines.append(f"| {r['ticker']} | {r['visible']} | {ACTION_ZH.get(r.get('now'), r.get('now') or '—')} | {pct(r.get('excess'))} | {r.get('sessions', '—')} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    picks, waits, latest, start = first_days()
    hist = json.loads(FUNDS.read_text(encoding="utf-8"))
    funds = [e for e in hist.get("events", []) if e["visible"] >= FUND_START and e.get("ticker")]
    pool = first_pool_days()
    tickers = sorted(set(picks) | set(waits) | set(pool) | {e["ticker"] for e in funds})
    px = fetch_prices(tickers, FUND_START)
    paper = json.loads(PAPER.read_text(encoding="utf-8")) if PAPER.exists() else None
    out = build(px, funds, picks, waits, latest, start, paper, pool)
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_MD.write_text(render(out), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("since", "agent", "waits", "funds")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
