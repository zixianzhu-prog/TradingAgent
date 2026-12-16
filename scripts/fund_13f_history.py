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


def book(rows: list[dict]) -> tuple[dict[str, dict], float]:
    """({issuer CUSIP (first 6 characters): {value, issuer, cusip}}, total long-equity value), options excluded.
    The 6-character issuer code survives renames and reverse splits, so a renamed holding is not read as new."""
    out: dict[str, dict] = {}
    total = 0.0
    for r in rows:
        if r.get("putCall"):
            continue
        total += r["value"]
        key = (r.get("cusip") or "").strip().upper()[:6] or "NAME:" + f13.norm(r["issuer"])
        p = out.setdefault(key, {"value": 0.0, "issuer": r["issuer"], "cusip": (r.get("cusip") or "").strip().upper()})
        p["value"] += r["value"]
    return out, total


def collect(agent: str) -> dict:
    """Every fund's quarterly books since START (cached by accession through fund_13f.get_text)."""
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
            positions, total = book(rows)
            quarters[period] = {"filed": filed, "accession": acc, "total": total, "positions": positions}
        stored["funds"][search] = {"filer": name, "cik": cik, "quarters": dict(sorted(quarters.items()))}
        print(f"  {search}: {len(quarters)} quarters")
        HOLDINGS.write_text(json.dumps(stored), encoding="utf-8")
    return stored


FIGI = ROOT / "state/fund-13f-cusip-map.json"
WEB_AGENT = "Mozilla/5.0 (compatible; research-script)"  # not SEC: no contact details are sent


def figi(cusips: list[str]) -> dict[str, str | None]:
    """CUSIP -> US equity ticker from OpenFIGI (free tier: 10 per request, 25 requests a minute), cached."""
    import ssl
    import time
    import urllib.error
    import urllib.request

    cache = f13.load(FIGI, {})
    todo = [c for c in dict.fromkeys(cusips) if c and len(c) == 9 and c not in cache]
    cafile = "/etc/ssl/cert.pem" if Path("/etc/ssl/cert.pem").exists() else None
    context = ssl.create_default_context(cafile=cafile)
    for i in range(0, len(todo), 10):
        chunk = todo[i:i + 10]
        body = json.dumps([{"idType": "ID_CUSIP", "idValue": c} for c in chunk]).encode()
        req = urllib.request.Request("https://api.openfigi.com/v3/mapping", data=body, method="POST",
                                     headers={"Content-Type": "application/json", "User-Agent": WEB_AGENT})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=30, context=context) as resp:
                    answers = json.loads(resp.read().decode())
                break
            except urllib.error.HTTPError as exc:
                if exc.code == 429:
                    time.sleep(60)
                    continue
                answers = [{}] * len(chunk)
                break
            except Exception:
                time.sleep(5)
                answers = [{}] * len(chunk)
        for c, ans in zip(chunk, answers):
            rows = ans.get("data") or []
            pick = next((r for r in rows if r.get("exchCode") == "US" and r.get("marketSector") == "Equity"), None) \
                or next((r for r in rows if r.get("ticker")), None)
            cache[c] = (pick or {}).get("ticker")
        time.sleep(2.6)
        if i % 200 == 0:
            FIGI.write_text(json.dumps(cache), encoding="utf-8")
    FIGI.write_text(json.dumps(cache), encoding="utf-8")
    return cache


def resolve(stored: dict, agent: str, keys_needed: set[str]) -> dict[str, str | None]:
    """{issuer key: ticker}: name match against today's SEC list first, then OpenFIGI by full CUSIP for the rest."""
    full, short = ticker_index(agent)
    sample: dict[str, dict] = {}
    for data in stored["funds"].values():
        for q in data["quarters"].values():
            for k, pos in q["positions"].items():
                sample.setdefault(k, pos)
    out = {k: match(pos["issuer"], full, short) for k, pos in sample.items()}
    missing = [sample[k]["cusip"] for k in keys_needed if not out.get(k) and k in sample]
    mapped = figi(missing)
    for k in keys_needed:
        if not out.get(k) and k in sample:
            t = mapped.get(sample[k]["cusip"])
            out[k] = t.replace("/", "-") if t else None
    return out


def initiations(stored: dict) -> list[dict]:
    out = []
    for fund, data in stored["funds"].items():
        periods = list(data["quarters"].items())
        for (p0, q0), (p1, q1) in zip(periods, periods[1:]):
            # Consecutive filings only: a gap of more than about one quarter makes "new" unreliable.
            if (date.fromisoformat(p1) - date.fromisoformat(p0)).days > 120 or not q1["total"]:
                continue
            for k, pos in q1["positions"].items():
                weight = pos["value"] / q1["total"]
                if k not in q0["positions"] and weight >= MIN_WEIGHT:
                    out.append({"fund": fund, "key": k, "issuer": pos["issuer"], "period": p1, "visible": q1["filed"],
                                "weight": round(weight, 4),
                                "url": f"https://www.sec.gov/Archives/edgar/data/{int(data['cik'])}/{q1['accession'].replace('-', '')}/"})
    return out


TOP5 = {"RA Capital Management", "Baker Bros. Advisors", "Perceptive Advisors", "RTW Investments", "Cormorant Asset Management"}
HEAVY = 0.03


def consensus(events: list[dict]) -> list[dict]:
    """One event per stock and report quarter where at least two funds opened a position; it becomes knowable when the
    second fund's 13F is public."""
    groups: dict[tuple[str, str], list[dict]] = {}
    for e in events:
        groups.setdefault((e["key"], e["period"]), []).append(e)
    out = []
    for (key, period), rows in groups.items():
        funds = sorted({r["fund"] for r in rows})
        if len(funds) < 2:
            continue
        first_by_fund = sorted(min(r["visible"] for r in rows if r["fund"] == f) for f in funds)
        out.append({"fund": "+".join(funds), "key": key, "ticker": rows[0].get("ticker"), "issuer": rows[0]["issuer"],
                    "period": period, "visible": first_by_fund[1], "funds": len(funds), "url": rows[0]["url"]})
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


def score(events: list[dict], px: dict) -> None:
    xbi = px.get("XBI", {})
    for e in events:
        series = px.get(e.get("ticker") or "") or {}
        e["outcomes"] = {str(h): outcome(series, xbi, e["visible"], h) if series else {"missing": True} for h in HORIZONS}


def values(rows: list[dict], horizon: int = 120) -> list[float]:
    return [e["outcomes"][str(horizon)]["excess"] for e in rows if (e["outcomes"][str(horizon)] or {}).get("excess") is not None]


PARTS = (("train", lambda e: e["visible"] < SPLIT), ("holdout", lambda e: e["visible"] >= SPLIT), ("all", lambda e: True))


def cohorts(events: list[dict], cons: list[dict]) -> dict:
    """The pre-registered stronger signals against all new positions (2026-12-15, written before the results)."""
    groups = {"all": events, "heavy": [e for e in events if e["weight"] >= HEAVY],
              "top5": [e for e in events if e["fund"] in TOP5], "consensus": cons}
    rest = {"heavy": [e for e in events if e["weight"] < HEAVY], "top5": [e for e in events if e["fund"] not in TOP5],
            "consensus": [e for e in events if (e["key"], e["period"]) not in {(c["key"], c["period"]) for c in cons}]}
    out = {}
    for name, rows in groups.items():
        out[name] = {part: {str(h): stats(values([e for e in rows if keep(e)], h)) for h in HORIZONS} for part, keep in PARTS}
        out[name]["events"] = len(rows)
        out[name]["missingPrice"] = sum(1 for e in rows if (e["outcomes"]["120"] or {}).get("missing"))
        out[name]["values120"] = values(rows)
        if name in rest:
            out[name]["restValues120"] = values(rest[name])
    return out


def evaluate(events: list[dict], px: dict) -> dict:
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


def latest_books(stored: dict, tickers: dict[str, str | None]) -> dict[str, list]:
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
        for k, pos in q["positions"].items():
            t = tickers.get(k)
            if t:
                out.setdefault(t, []).append({"fund": fund, "period": period, "filed": q["filed"],
                                              "weight": round(pos["value"] / q["total"], 4) if q["total"] else None})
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
             f"> 代码覆盖：持仓按 CUSIP 前 6 位认同一发行人。{s['events']} 次新建仓里，按名称对上今天的 SEC 代码表 {s['mappedByName']} 次，"
             f"再用 OpenFIGI 按 CUSIP 补到 {s['mapped']} 次；有股价可算的 {s['priced']} 次，"
             f"其余 {s['unmatchedShare']:.0%} 多是后来退市或被收购的公司，查不到股价而被漏掉（幸存者偏差，结果偏好看）。", "",
             "## 所有基金合计", "", "| 样本 | 期限 | 样本数 | 平均超额 XBI | 中位数 | 跑赢 XBI |", "|---|---|---:|---:|---:|---:|"]
    for part, label in (("train", f"规则期（{SPLIT[:4]} 年以前）"), ("holdout", f"检验期（{SPLIT[:4]} 年起）"), ("all", "全部")):
        for h in HORIZONS:
            m = payload["pooled"][part][str(h)]
            lines.append(f"| {label} | {h} 个交易日 | {m['n']} | {pct(m['mean'])} | {pct(m['median'])} | {hit(m['hit'])} |")
    names = {"all": "全部新建仓", "heavy": f"重仓新建（占组合至少 {HEAVY:.0%}）", "top5": "五家顶级基金的新建仓",
             "consensus": "多家共识（同季至少 2 家新建，从第二家公开起算）"}
    lines += ["", "## 强信号分组（2026-12-15 看结果之前定好）", "",
              "| 分组 | 次数 | 规则期 120 日中位数 | 规则期跑赢 | 检验期 120 日中位数 | 检验期跑赢 | 全部 120 日平均 | 全部 1 年中位数 |",
              "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for key, label in names.items():
        g = payload.get("cohorts", {}).get(key)
        if not g:
            continue
        lines.append(f"| {label} | {g['events']} | {pct(g['train']['120']['median'])} | {hit(g['train']['120']['hit'])} | "
                     f"{pct(g['holdout']['120']['median'])} | {hit(g['holdout']['120']['hit'])} | {pct(g['all']['120']['mean'])} | "
                     f"{pct(g['all']['252']['median'])} |")
    lines += ["", "三个强信号分组和其余新建仓的比较（置换检验、多重检验校正）见 outputs/backtest-ledger.md。"]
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
    latest = {k for d in stored["funds"].values() if d["quarters"] for k in d["quarters"][max(d["quarters"])]["positions"]}
    full, short = ticker_index(agent)
    by_name = sum(1 for e in events if match(e["issuer"], full, short))
    # Every issuer held since START (not only new positions), so the 13F clone portfolios can price whole books.
    held = {k for d in stored["funds"].values() for p, q in d["quarters"].items() if p >= START for k in q["positions"]}
    tickers = resolve(stored, agent, {e["key"] for e in events} | latest | held)
    for e in events:
        e["ticker"] = tickers.get(e["key"])
    cons = consensus(events)
    px = prices(sorted({e["ticker"] for e in events if e["ticker"]}))
    score(events, px)
    score(cons, px)
    result = evaluate(events, px)
    groups = cohorts(events, cons)
    tickets = f13.load(ROOT / "state/order-tickets.json", {}).get("tickets", [])
    ready = sorted({t["ticker"] for t in tickets if t.get("serenityDecision") == "research-ready"})
    books = latest_books(stored, tickers)
    top = {t: sorted(({**r, "status": result["funds"].get(r["fund"], {}).get("status")} for r in books.get(t, [])),
                     key=lambda r: -(r["weight"] or 0)) for t in ready}
    quarters = [q for d in stored["funds"].values() for q in d["quarters"].values()]
    mapped = sum(1 for e in events if e["ticker"])
    priced = sum(1 for e in events if not (e["outcomes"]["120"] or {}).get("missing"))
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "start": START, "split": SPLIT,
               "minWeight": MIN_WEIGHT, "method": __doc__.split("\n\n")[2].strip(),
               "summary": {"funds": len(stored["funds"]), "quarters": len(quarters), "events": len(events),
                           "mappedByName": by_name, "mapped": mapped, "priced": priced,
                           "unmatchedShare": round(1 - priced / len(events), 3) if events else None,
                           "holdoutPassed": sorted(f for f, r in result["funds"].items() if r["status"] == "holdout-passed")},
               "funds": result["funds"], "pooled": result["pooled"], "cohorts": groups, "topChoices": top,
               "tickerMap": {k: v for k, v in sorted(tickers.items()) if v},
               "consensusEvents": [{k: c.get(k) for k in ("fund", "ticker", "issuer", "period", "visible", "funds", "outcomes")} for c in cons],
               "events": [{k: e.get(k) for k in ("fund", "ticker", "issuer", "period", "visible", "weight", "url", "outcomes")} for e in events]}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
