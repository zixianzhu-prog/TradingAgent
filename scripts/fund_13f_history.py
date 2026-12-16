"""13F track records of specialist life-science funds: did their new positions beat XBI?

Peter's goal is to match our top choices to top funds. Overlap alone says little unless the funds themselves have a
record, and 13D/13G first stakes give each fund only a handful of samples. 13F gives every quarter-end long position of
a fund managing over $100M, so every new position since 2018 is a sample.

Method (pre-registered before reading the results, 2026-12-15):
- Each fund's 13F-HR filings (amendments ignored; for a quarter filed twice, the first filing is used).
- A new position: a stock the fund did not hold in the previous quarter's filing, at least 0.5% of the filing's
  reported long-equity value (options excluded). Re-entries after a quarter out count again.
- Visible date: the 13F filing date. Entry: the first close after it, so the 45-day reporting lag is not a free look.
- Outcome: the stock's return minus XBI's over 120 and 252 trading days. A stock that stops trading is carried at its
  last close and marked "ended".
- A fund qualifies on the same rule as the forward benchmark: at least 20 matured 120-day samples, mean excess above
  0 and at least half beating XBI. The rule is set on 2018-2022 filings and checked on 2023 and later ("holdout").

Limits: issuers are matched to tickers by name against today's SEC ticker list, so companies that later delisted or
were acquired are usually unmatched and missing (survivorship: results look better than they were). The unmatched
share is reported per fund. 13F shows positions 45 days late and only long US equity.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/fund_13f_history.py
"""
from __future__ import annotations

import json
import os
import re
import statistics
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import fund_13f as f13  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/fund-13f-history.json"
HOLDINGS = ROOT / "state/fund-13f-history-holdings.json"
PRICES = ROOT / "state/fund-13f-history-prices.json"
REPORT = ROOT / "outputs/fund-13f-history.md"
START = "2018-01-01"
SPLIT = "2023-01-01"          # rule set on filings before this date, checked on filings from it
MIN_WEIGHT = 0.005
HORIZONS = (120, 252)
MIN_MATURE = 20


def filings(cik: str, agent: str) -> list[tuple[str, str, str]]:
    """[(accession, filing date, period)] of original 13F-HR filings since START, oldest first, one per period."""
    subs = f13.get_json(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json", agent)
    blocks = [subs.get("filings", {}).get("recent", {})]
    for extra in subs.get("filings", {}).get("files", []):
        try:
            blocks.append(f13.get_json("https://data.sec.gov/submissions/" + extra["name"], agent))
        except Exception:
            continue
    rows = []
    for b in blocks:
        rows += [(a, d, p) for f, a, d, p in zip(b.get("form", []), b.get("accessionNumber", []), b.get("filingDate", []),
                                                b.get("reportDate", [])) if f == "13F-HR" and d >= START and p]
    first: dict[str, tuple[str, str, str]] = {}
    for a, d, p in sorted(rows, key=lambda r: r[1]):
        first.setdefault(p, (a, d, p))
    return sorted(first.values(), key=lambda r: r[2])


def ticker_index(agent: str) -> tuple[dict[str, str], dict[str, tuple[str, str]]]:
    """Two name keys onto today's SEC ticker list: the full normalized name, and the first two words when unique
    (kept with the full normalized title, so the remaining words can be checked)."""
    rows = f13.mapper.http_json("https://www.sec.gov/files/company_tickers.json", agent).values()
    full: dict[str, str] = {}
    short: dict[str, set] = {}
    for r in rows:
        name, t = r.get("title", ""), r.get("ticker", "")
        if not name or not t or "-" in t:
            continue
        full.setdefault(f13.norm(name), t)
        short.setdefault(f13.issuer_key(name), set()).add((t, f13.norm(name)))
    unique = {k: next(iter(v)) for k, v in short.items() if k and len(v) == 1}
    return full, unique


def words_agree(issuer: str, title: str) -> bool:
    """Every word both names have must start with the same three letters ("machs" ~ "machines"), so a truncated 13F
    name cannot land on a different company that shares two words ("TURNING POINT THERAPEUTICS" is not
    Turning Point Brands)."""
    return all(a[:3] == b[:3] for a, b in zip(issuer.split(), title.split()))


def match(issuer: str, full: dict[str, str], short: dict[str, tuple[str, str]]) -> str | None:
    key = f13.norm(issuer)
    if key in full:
        return full[key]
    hit = short.get(f13.issuer_key(issuer))
    return hit[0] if hit and words_agree(key, hit[1]) else None


def book(rows: list[dict], full: dict, short: dict) -> tuple[dict[str, float], float, float]:
    """({ticker: value}, total long-equity value, unmatched value) for one information table, options excluded."""
    out: dict[str, float] = {}
    total = unmatched = 0.0
    for r in rows:
        if r.get("putCall"):
            continue
        total += r["value"]
        t = match(r["issuer"], full, short)
        if t:
            out[t] = out.get(t, 0.0) + r["value"]
        else:
            unmatched += r["value"]
    return out, total, unmatched


def collect(agent: str) -> dict:
    """Every fund's quarterly books since START (cached by accession through fund_13f.get_text)."""
    full, short = ticker_index(agent)
    stored = f13.load(HOLDINGS, {"funds": {}})
    for search, must in f13.FUNDS.items():
        try:
            hit = f13.find_filer(search, must, agent)
        except Exception as exc:
            print(f"  {search}: lookup failed ({str(exc)[:80]})")
            continue
        if not hit:
            print(f"  {search}: no 13F filer")
            continue
        cik, name = hit[0], hit[1]
        quarters = stored["funds"].get(search, {}).get("quarters", {})
        for acc, filed, period in filings(cik, agent):
            if period in quarters:
                continue
            try:
                rows = f13.holdings(cik, acc, agent)
            except Exception as exc:
                print(f"  {search} {period}: {str(exc)[:60]}")
                continue
            positions, total, unmatched = book(rows, full, short)
            quarters[period] = {"filed": filed, "accession": acc, "total": total, "unmatched": unmatched,
                                "positions": positions}
        stored["funds"][search] = {"filer": name, "cik": cik, "quarters": dict(sorted(quarters.items()))}
        print(f"  {search}: {len(quarters)} quarters")
        HOLDINGS.write_text(json.dumps(stored), encoding="utf-8")
    return stored


def initiations(stored: dict) -> list[dict]:
    out = []
    for fund, data in stored["funds"].items():
        periods = list(data["quarters"].items())
        for (p0, q0), (p1, q1) in zip(periods, periods[1:]):
            # Consecutive filings only: a gap of more than about one quarter makes "new" unreliable.
            if (date.fromisoformat(p1) - date.fromisoformat(p0)).days > 120 or not q1["total"]:
                continue
            for t, value in q1["positions"].items():
                weight = value / q1["total"]
                if t not in q0["positions"] and weight >= MIN_WEIGHT:
                    out.append({"fund": fund, "ticker": t, "period": p1, "visible": q1["filed"], "weight": round(weight, 4),
                                "url": f"https://www.sec.gov/Archives/edgar/data/{int(data['cik'])}/{q1['accession'].replace('-', '')}/"})
    return out


def prices(tickers: list[str]) -> dict[str, dict[str, float]]:
    import yfinance as yf

    stored = f13.load(PRICES, {})
    # Closes are refreshed weekly so newer positions can mature; otherwise only new tickers are fetched.
    as_of = stored.pop("_asOf", "")
    if not as_of or (date.today() - date.fromisoformat(as_of)).days > 6:
        stored = {}
    need = sorted(set(tickers) - set(stored)) + ([] if "XBI" in stored else ["XBI"])
    for i in range(0, len(need), 100):
        chunk = need[i:i + 100]
        frame = yf.download(chunk, start=START, auto_adjust=True, progress=False, group_by="ticker", threads=True)
        for t in chunk:
            try:
                s = (frame[t]["Close"] if len(chunk) > 1 else frame["Close"]).dropna()
            except Exception:
                s = []
            stored[t] = {d.strftime("%Y-%m-%d"): round(float(v), 4) for d, v in getattr(s, "items", lambda: [])()}
    PRICES.write_text(json.dumps({**stored, "_asOf": as_of if as_of and stored and not need else date.today().isoformat()}),
                      encoding="utf-8")
    return stored


def outcome(series: dict[str, float], xbi: dict[str, float], visible: str, horizon: int) -> dict | None:
    xdays = sorted(d for d in xbi if d > visible)
    if len(xdays) <= horizon:
        return None  # not matured yet
    start, end = xdays[0], xdays[horizon]
    sdays = sorted(series)
    entry = next((d for d in sdays if d >= start), None)
    if not entry or entry > xdays[min(5, len(xdays) - 1)]:
        return {"missing": True}
    last = max((d for d in sdays if d <= end), default=None)
    ended = last is not None and last < xdays[horizon - 5]
    stock = series[last] / series[entry] - 1
    bench = xbi[end] / xbi[start] - 1
    return {"excess": round(stock - bench, 4), "ended": ended}


def stats(values: list[float]) -> dict:
    if not values:
        return {"n": 0, "mean": None, "median": None, "hit": None}
    return {"n": len(values), "mean": round(statistics.mean(values), 4), "median": round(statistics.median(values), 4),
            "hit": round(sum(v > 0 for v in values) / len(values), 3)}


def qualifies(s: dict) -> bool:
    return s["n"] >= MIN_MATURE and (s["mean"] or 0) > 0 and (s["hit"] or 0) >= 0.5


def evaluate(events: list[dict], px: dict) -> dict:
    xbi = px.get("XBI", {})
    for e in events:
        series = px.get(e["ticker"]) or {}
        e["outcomes"] = {str(h): outcome(series, xbi, e["visible"], h) if series else {"missing": True} for h in HORIZONS}
    funds = {}
    for fund in sorted({e["fund"] for e in events}):
        rows = [e for e in events if e["fund"] == fund]
        out = {}
        for part, keep in (("train", lambda e: e["visible"] < SPLIT), ("holdout", lambda e: e["visible"] >= SPLIT),
                           ("all", lambda e: True)):
            sel = [e for e in rows if keep(e)]
            out[part] = {str(h): stats([e["outcomes"][str(h)]["excess"] for e in sel
                                        if (e["outcomes"][str(h)] or {}).get("excess") is not None]) for h in HORIZONS}
            out[part]["events"] = len(sel)
            out[part]["missingPrice"] = sum(1 for e in sel if (e["outcomes"]["120"] or {}).get("missing"))
        train, hold = out["train"]["120"], out["holdout"]["120"]
        if not qualifies(train):
            status = "train-not-qualified" if train["n"] >= MIN_MATURE else "insufficient-sample"
        elif hold["n"] < MIN_MATURE:
            status = "train-qualified-holdout-small"
        else:
            status = "holdout-passed" if qualifies(hold) else "holdout-failed"
        out["status"] = status
        funds[fund] = out
    pooled = {part: {str(h): stats([e["outcomes"][str(h)]["excess"] for e in events
                                    if keep(e) and (e["outcomes"][str(h)] or {}).get("excess") is not None]) for h in HORIZONS}
              for part, keep in (("train", lambda e: e["visible"] < SPLIT), ("holdout", lambda e: e["visible"] >= SPLIT),
                                 ("all", lambda e: True))}
    return {"funds": funds, "pooled": pooled}


def latest_books(stored: dict) -> dict[str, dict]:
    """{ticker: [{fund, period, filed, weight}]} from each fund's latest filing, for matching our top choices."""
    newest = max((max(d["quarters"]) for d in stored["funds"].values() if d["quarters"]), default="")
    out: dict[str, list] = {}
    for fund, d in stored["funds"].items():
        if not d["quarters"]:
            continue
        period = max(d["quarters"])
        if (date.fromisoformat(newest) - date.fromisoformat(period)).days > 200:  # stopped filing; its book is not current
            continue
        q = d["quarters"][period]
        for t, v in q["positions"].items():
            out.setdefault(t, []).append({"fund": fund, "period": period, "filed": q["filed"],
                                          "weight": round(v / q["total"], 4) if q["total"] else None})
    return out


def render(payload: dict) -> str:
    labels = {"holdout-passed": "规则期和检验期都通过", "holdout-failed": "规则期通过、检验期没通过",
              "train-qualified-holdout-small": "规则期通过、检验期样本不足", "train-not-qualified": "规则期没通过",
              "insufficient-sample": "样本不足"}
    pct = lambda v: "—" if v is None else f"{v:+.1%}"
    hit = lambda v: "—" if v is None else f"{v:.0%}"
    s = payload["summary"]
    lines = ["# 专业基金 13F 历史成绩单", "",
             f"> 生成：{payload['generatedAt']}。{s['funds']} 家基金，{s['quarters']} 份季度持仓，新建仓 {s['events']} 次"
             f"（{payload['start'][:4]} 年起，单个仓位至少占组合 {MIN_WEIGHT:.1%}）。", "",
             "规则在看结果之前定好：从 13F 公开那天之后的第一个收盘价开始算，比较之后 120 个交易日和 1 年相对 XBI 的表现。"
             f"基金要在 {SPLIT[:4]} 年以前的样本里达到正式门槛（至少 {MIN_MATURE} 个成熟样本、平均跑赢 XBI、至少一半跑赢），"
             f"再在 {SPLIT[:4]} 年以后的样本里重复通过，才算历史上站得住。", "",
             f"> 幸存者偏差：发行人按名称对到今天的 SEC 股票代码表，后来退市或被收购的公司大多对不上，会被漏掉，结果偏好。"
             f"新建仓里有 {s['unmatchedShare']:.0%} 的持仓市值对不上代码。", "",
             "## 所有基金合计", "", "| 样本 | 期限 | 样本数 | 平均超额 XBI | 中位数 | 跑赢 XBI |", "|---|---|---:|---:|---:|---:|"]
    for part, label in (("train", f"规则期（{SPLIT[:4]} 年以前）"), ("holdout", f"检验期（{SPLIT[:4]} 年起）"), ("all", "全部")):
        for h in HORIZONS:
            m = payload["pooled"][part][str(h)]
            lines.append(f"| {label} | {h} 个交易日 | {m['n']} | {pct(m['mean'])} | {pct(m['median'])} | {hit(m['hit'])} |")
    lines += ["", "## 每家基金（120 个交易日）", "",
              "| 基金 | 规则期样本 | 规则期平均超额 | 规则期跑赢 | 检验期样本 | 检验期平均超额 | 检验期跑赢 | 1 年平均超额（全部） | 结论 |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    order = {"holdout-passed": 0, "train-qualified-holdout-small": 1, "holdout-failed": 2, "train-not-qualified": 3, "insufficient-sample": 4}
    for fund, r in sorted(payload["funds"].items(), key=lambda kv: (order[kv[1]["status"]], -kv[1]["all"]["120"]["n"])):
        tr, ho, yr = r["train"]["120"], r["holdout"]["120"], r["all"]["252"]
        lines.append(f"| {fund} | {tr['n']} | {pct(tr['mean'])} | {hit(tr['hit'])} | {ho['n']} | {pct(ho['mean'])} | {hit(ho['hit'])} | "
                     f"{pct(yr['mean'])} | {labels[r['status']]} |")
    lines += ["", "## 我们的 research-ready 公司，现在被哪些基金持有", "",
              "| 公司 | 最新 13F 持有的基金（占组合比例；该基金历史结论） |", "|---|---|"]
    for t, rows in payload["topChoices"].items():
        cell = "；".join(f"{r['fund']}（{r['weight']:.1%}；{labels.get(r['status'], '—')}）" for r in rows) or "最新 13F 里没有"
        lines.append(f"| {t} | {cell} |")
    lines += ["", "说明：基金持有我们的公司，只说明两边关注同一家公司；只有历史上站得住的基金持有，才算有分量的印证，"
              "而且仍不是买入信号。"]
    return "\n".join(lines) + "\n"


def main() -> None:
    agent = os.getenv("SEC_USER_AGENT", "")
    if "@" not in agent:
        sys.exit("Set SEC_USER_AGENT with your contact email (SEC fair-access policy).")
    stored = collect(agent)
    events = initiations(stored)
    px = prices(sorted({e["ticker"] for e in events}))
    result = evaluate(events, px)
    tickets = f13.load(ROOT / "state/order-tickets.json", {}).get("tickets", [])
    ready = sorted({t["ticker"] for t in tickets if t.get("serenityDecision") == "research-ready"})
    books = latest_books(stored)
    top = {t: sorted(({**r, "status": result["funds"].get(r["fund"], {}).get("status")} for r in books.get(t, [])),
                     key=lambda r: -(r["weight"] or 0)) for t in ready}
    quarters = [q for d in stored["funds"].values() for q in d["quarters"].values()]
    total = sum(q["total"] for q in quarters) or 1
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "start": START, "split": SPLIT,
               "minWeight": MIN_WEIGHT, "method": __doc__.split("\n\n")[2].strip(),
               "summary": {"funds": len(stored["funds"]), "quarters": len(quarters), "events": len(events),
                           "unmatchedShare": round(sum(q["unmatched"] for q in quarters) / total, 3),
                           "holdoutPassed": sorted(f for f, r in result["funds"].items() if r["status"] == "holdout-passed")},
               "funds": result["funds"], "pooled": result["pooled"], "topChoices": top,
               "events": [{k: e[k] for k in ("fund", "ticker", "period", "visible", "weight", "url", "outcomes")} for e in events]}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
