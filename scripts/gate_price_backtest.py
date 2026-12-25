"""Gate plus price range: the agent's real buy rule, replayed at the 10 gate-backtest dates.

The gate backtest shows which companies were research-ready on each date. A ticket buys only when the price is inside
the range from the 5-year scenarios. This rebuilds that limit price on each date from what was public then.

Method (pre-registered 2026-12-16, before reading the results; see docs/agent-memory.md):
- Only SEC XBRL facts filed on or before the date. Revenue basis: the latest quarter x 4 (Q4 = fiscal year less the
  first nine months); start growth: the lower of the latest quarter year over year and the latest fiscal year.
- Growth paths, case multiples and the limit formula are today's (calibrate_growth.growth_paths; base case at least 12%
  a year, bear case no worse than -10% a year, the lower of the two prices). Industry: Damodaran "Healthcare
  Information and Technology" for all (fundamental growth 5.32%, P/S 4.7x, today's table). Base multiple: the AI-medicine
  peer median P/S on June 30 of that year (state/exit-multiple-history.json); bear multiple 4.7x.
- Dilution: yearly growth of cover-page shares over about two years before the date, split-adjusted, 0-25%, 3% if
  unknown. Net debt: interest-bearing debt less cash and short-term investments on the latest balance sheet.
- Annualized revenue under $20M: net cash method, in range only if market value is at most net cash.
- Primary test: research-ready and in range vs specialist-fund new positions public within 91 days of the date, 120
  trading days vs XBI (backtest ledger). Secondary: research-ready in range vs research-ready above the range.

Limits: today's Damodaran tables and today's limit formula (a mild look-ahead); the gate backtest's own look-ahead risk;
foreign filers reporting in other currencies have no basis; delisted companies Yahoo no longer prices drop out.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/gate_price_backtest.py
"""
from __future__ import annotations

import json
import os
import statistics
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import agent_vs_funds as avf  # noqa: E402
import calibrate_growth as cg  # noqa: E402
import fund_13f_history as fh  # noqa: E402
import gate_backtest as gb  # noqa: E402
from backtest_order_rule import IFRS_REVENUE, REVENUE  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/gate-price-backtest.json"
REPORT = ROOT / "outputs/gate-price-backtest.md"
CACHE = ROOT / "state/serenity-source-cache/xbrl"
EXTRA = ROOT / "state/gate-backtest/xbrl"
FUNDAMENTAL, HISTORICAL, BEAR_PS = 0.0532, 0.1557, 4.7
POLICY, BEAR_FLOOR, YEARS = 0.12, -0.10, 5
MIN_REVENUE = 20e6
DECIDED = ("research-ready", "watch", "reject", "not-ai-medicine")   # "incomplete" is still being graded
CASH = ("CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", "Cash")
SHORT_TERM = ("ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent",
              "HeldToMaturitySecuritiesCurrent")
DEBT = ("LongTermDebt", "LongTermDebtNoncurrent", "ConvertibleNotesPayable", "ConvertibleDebtNoncurrent", "ConvertibleLongTermNotesPayable",
        "LongTermNotesPayable", "SeniorNotes", "NotesPayable", "LongTermLoansPayable", "DebtInstrumentCarryingAmount",
        "LongTermDebtAndCapitalLeaseObligations", "SecuredDebt")


def facts_for(ticker: str, cik: str | None, agent: str) -> dict:
    cached = CACHE / f"companyfacts-{ticker}.json"
    if cached.exists():
        return json.loads(cached.read_text(encoding="utf-8"))
    if not cik:
        return {}
    path = EXTRA / f"{int(cik):010d}.json"
    if not path.exists():
        import fund_13f as f13
        try:
            data = f13.get_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json", agent)
        except Exception:
            data = {}
        EXTRA.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data), encoding="utf-8")
    return json.loads(path.read_text(encoding="utf-8"))


def _known(facts: dict, tags, as_of: str, taxonomy: str = "us-gaap", unit: str = "USD") -> list[dict]:
    out = []
    for tag in tags:
        for x in facts.get("facts", {}).get(taxonomy, {}).get(tag, {}).get("units", {}).get(unit, []):
            if x.get("filed", "9999") <= as_of:
                out.append({**x, "tag": tag})
    return out


def revenue_periods(facts: dict, as_of: str) -> dict[tuple[str, str], float]:
    """{(start, end): value} for revenue known on the date; the latest filing on or before it wins."""
    best = {}
    rows = _known(facts, REVENUE, as_of) + _known(facts, IFRS_REVENUE, as_of, "ifrs-full")
    for x in rows:
        if not x.get("start"):
            continue
        key = (x["start"], x["end"])
        if key not in best or x["filed"] > best[key]["filed"]:
            best[key] = x
    return {k: v["val"] for k, v in best.items()}


def _days(a: str, b: str) -> int:
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def revenue_basis(facts: dict, as_of: str) -> dict | None:
    periods = revenue_periods(facts, as_of)
    quarters = {e: v for (s, e), v in periods.items() if 80 <= _days(s, e) <= 100}
    years = {(s, e): v for (s, e), v in periods.items() if 350 <= _days(s, e) <= 380}
    for (s, e), v in years.items():  # Q4 = fiscal year less the first nine months
        nine = [val for (s2, e2), val in periods.items() if s2 == s and 260 <= _days(s2, e2) <= 285]
        if nine and e not in quarters:
            quarters[e] = v - nine[0]
    fy = sorted(years.items(), key=lambda kv: kv[0][1])
    fy_growth = fy[-1][1] / fy[-2][1] - 1 if len(fy) >= 2 and fy[-2][1] > 0 and _days(fy[-2][0][1], fy[-1][0][1]) > 300 else None
    if quarters:
        end = max(quarters)
        if _days(end, as_of) <= 200:
            prior = [v for e, v in quarters.items() if 350 <= _days(e, end) <= 380]
            q_growth = quarters[end] / prior[0] - 1 if prior and prior[0] > 0 else None
            growths = [g for g in (q_growth, fy_growth) if g is not None]
            recent = sorted(e for e in quarters if 0 <= _days(e, end) <= 370)[-4:]
            ttm = sum(quarters[e] for e in recent) if len(recent) == 4 and _days(recent[0], end) >= 250 else None
            before = [quarters[e] for e in recent[:-1]]
            spike = len(before) == 3 and statistics.median(before) > 0 and quarters[end] > 2 * statistics.median(before)
            return {"basis": quarters[end] * 4, "basisPeriod": end, "basisKind": "quarter x 4", "quarterYoy": q_growth,
                    "fiscalYoy": fy_growth, "start": min(growths) if growths else None, "ttm": ttm, "spike": spike}
    if fy and _days(fy[-1][0][1], as_of) <= 450:
        return {"basis": fy[-1][1], "basisPeriod": fy[-1][0][1], "basisKind": "fiscal year", "quarterYoy": None,
                "fiscalYoy": fy_growth, "start": fy_growth}
    return None


def _instant(facts: dict, tags, as_of: str, taxonomy="us-gaap", unit="USD") -> dict[str, float]:
    """{balance-sheet date: largest value across the tags} for instants known on the date."""
    out = {}
    for x in _known(facts, tags, as_of, taxonomy, unit):
        if x.get("start"):
            continue
        out[x["end"]] = max(out.get(x["end"], float("-inf")), x["val"])
    return out


def net_debt(facts: dict, as_of: str) -> dict | None:
    cash = _instant(facts, CASH, as_of)
    if not cash:
        return None
    day = max(cash)
    st = _instant(facts, SHORT_TERM, as_of).get(day, 0.0)
    debt = _instant(facts, DEBT, as_of).get(day, 0.0)
    return {"date": day, "cash": cash[day], "shortTerm": st, "debt": debt, "netDebt": debt - cash[day] - st}


LIQUID_V3 = SHORT_TERM + ("DebtSecuritiesAvailableForSaleExcludingAccruedInterestCurrent", "DebtSecuritiesAvailableForSaleExcludingAccruedInterest",
                          "AvailableForSaleSecuritiesDebtSecurities", "MarketableSecurities", "AvailableForSaleSecurities")


def net_debt_v3(facts: dict, as_of: str) -> dict | None:
    nd = net_debt(facts, as_of)
    if not nd:
        return None
    st = max(nd["shortTerm"], _instant(facts, LIQUID_V3, as_of).get(nd["date"], 0.0))
    return {**nd, "shortTerm": st, "netDebt": nd["debt"] - nd["cash"] - st}


def cover_shares(facts: dict, as_of: str) -> list[tuple[str, float]]:
    """[(filing date, shares)] from cover pages known on the date; share classes in one filing are summed."""
    by = {}
    for x in facts.get("facts", {}).get("dei", {}).get("EntityCommonStockSharesOutstanding", {}).get("units", {}).get("shares", []):
        if x.get("filed", "9999") <= as_of:
            by.setdefault((x["accn"], x["filed"]), 0.0)
            by[(x["accn"], x["filed"])] += x["val"]
    out = sorted((filed, v) for (_, filed), v in by.items() if v > 0)
    if out:
        return out
    # Several share classes and no cover total in XBRL (SDGR, BFLY, HYPR, CLOV): the quarter's weighted basic shares.
    best = {}
    for x in facts.get("facts", {}).get("us-gaap", {}).get("WeightedAverageNumberOfSharesOutstandingBasic", {}).get("units", {}).get("shares", []):
        if x.get("filed", "9999") <= as_of and x.get("start") and 80 <= _days(x["start"], x["end"]) <= 100 and x["val"] > 0:
            if x["end"] not in best or x["filed"] > best[x["end"]][0]:
                best[x["end"]] = (x["filed"], x["val"])
    return sorted((f, v) for f, v in best.values())


def split_factor(splits: dict[str, float], after: str, until: str | None = None) -> float:
    f = 1.0
    for d, s in splits.items():
        if d > after and (until is None or d <= until) and s and s > 0:
            f *= s
    return f


def dilution(shares: list[tuple[str, float]], splits: dict[str, float]) -> tuple[float, str]:
    if len(shares) < 2:
        return 0.03, "unknown (3%)"
    last_day, last = shares[-1]
    old = [(d, v) for d, v in shares if 550 <= _days(d, last_day) <= 900]
    if not old:
        return 0.03, "unknown (3%)"
    d0, v0 = old[-1]
    v0 *= split_factor(splits, d0, last_day)
    rate = (last / v0) ** (365 / _days(d0, last_day)) - 1
    return max(0.0, min(0.25, rate)), f"cover shares {d0} to {last_day}"


def limit_check(basis: dict | None, nd: dict | None, cap: float, base_ps: float, dil: float, bear_ps: float = BEAR_PS) -> dict:
    """Today's limit formula on the date's numbers; returns in-range and the gap to the limit."""
    net = (nd or {}).get("netDebt")
    if basis is None or basis["basis"] < MIN_REVENUE:
        if net is None:
            return {"method": "net cash", "status": "no-data"}
        cash = -net
        return {"method": "net cash", "upperEquity": round(cash), "inRange": cash > 0 and cap <= cash,
                "gap": round(cap / cash - 1, 3) if cash > 0 else None, "status": "ok"}
    if basis.get("start") is None:
        return {"method": "scenario", "status": "no-growth"}
    start = max(-0.5, min(1.5, basis["start"]))
    paths = cg.growth_paths(start, FUNDAMENTAL, HISTORICAL)["cagr"]
    debt = net or 0.0
    factor = (1 + dil) ** YEARS
    base_eq = max(0.0, basis["basis"] * (1 + paths["base"]) ** YEARS * base_ps - debt) / factor / (1 + POLICY) ** YEARS
    bear_eq = max(0.0, basis["basis"] * (1 + paths["bear"]) ** YEARS * bear_ps - debt) / factor / (1 + BEAR_FLOOR) ** YEARS
    upper = min(base_eq, bear_eq)
    return {"method": "scenario", "start": round(start, 4), "baseCagr": paths["base"], "bearCagr": paths["bear"],
            "basePs": round(base_ps, 2), "dilution": round(dil, 4), "upperEquity": round(upper),
            "inRange": upper > 0 and cap <= upper, "gap": round(cap / upper - 1, 3) if upper > 0 else None, "status": "ok"}


def closes_with_splits(tickers: list[str]):
    import yfinance as yf
    frame = yf.download(tickers, start="2016-01-01", auto_adjust=False, actions=True, progress=False, group_by="ticker", threads=True)
    out = {}
    for t in tickers:
        try:
            sub = (frame[t] if len(tickers) > 1 else frame).dropna(subset=["Close"])
        except KeyError:
            continue
        if sub.empty:
            continue
        close = {d.strftime("%Y-%m-%d"): float(v) for d, v in sub["Close"].items()}
        splits = {d.strftime("%Y-%m-%d"): float(v) for d, v in sub.get("Stock Splits", {}).items() if v} if "Stock Splits" in sub else {}
        out[t] = {"close": close, "splits": splits}
    return out


def evaluate_pick(c: dict, as_of: str, facts: dict, px: dict | None, base_ps: float, sic: int | None = None) -> dict:
    row = {"ticker": c["ticker"], "visible": as_of, "group": c["gates"]["decision"]}
    if not px:
        return {**row, "status": "no-price"}
    day = max((d for d in px["close"] if d <= as_of), default=None)
    shares = cover_shares(facts, as_of)
    if not day or _days(day, as_of) > 7 or not shares:
        return {**row, "status": "no-price" if not day or _days(day, as_of) > 7 else "no-shares"}
    s_day, s_val = shares[-1]
    cap = px["close"][day] * s_val * split_factor(px["splits"], s_day)
    basis, nd = revenue_basis(facts, as_of), net_debt(facts, as_of)
    dil, dil_basis = dilution(shares, px["splits"])
    check = limit_check(basis, nd, cap, base_ps, dil)
    # Data checks (added after the first run, 2026-12-16; the P/S band is the order-rule backtest's): a market value under
    # $5M or a P/S outside 0.05-200 means price and share data do not line up (OTC quotes, reverse splits Yahoo misdates).
    ps = cap / basis["basis"] if basis and basis["basis"] > 0 else None
    if cap < 5e6 or (check.get("method") == "scenario" and ps is not None and not 0.05 <= ps <= 200):
        check = {**check, "status": "implausible", "inRange": None}
    b2, base2, bear2, ind = v2_inputs(basis, sic, base_ps)
    c2 = limit_check(b2, nd, cap, base2, dil, bear2) if check.get("status") == "ok" else {"status": check.get("status")}
    check = {**check, "industryV2": ind, "basisKindV2": (b2 or {}).get("basisKind"),
             "inRangeV2": c2.get("inRange") if c2.get("status") == "ok" else None, "gapV2": c2.get("gap")}
    # v3, pre-registered 2026-12-18: trailing four quarters as the revenue basis, and securities tagged outside SHORT_TERM.
    b3 = {**basis, "basis": basis["ttm"], "basisKind": "ttm"} if basis and basis.get("ttm") else basis
    nd3 = net_debt_v3(facts, as_of)
    c3 = limit_check(b3, nd3, cap, base_ps, dil) if check.get("status") == "ok" else {"status": check.get("status")}
    ps3 = cap / b3["basis"] if b3 and b3["basis"] > 0 else None
    if c3.get("status") == "ok" and c3.get("method") == "scenario" and ps3 is not None and not 0.05 <= ps3 <= 200:
        c3 = {"status": "implausible"}
    check = {**check, "inRangeV3": c3.get("inRange") if c3.get("status") == "ok" else None, "gapV3": c3.get("gap")}
    return {**row, "priceDate": day, "marketCap": round(cap), "sharesDate": s_day,
            "revenueBasis": None if not basis else round(basis["basis"]), "basisKind": (basis or {}).get("basisKind"),
            "basisPeriod": (basis or {}).get("basisPeriod"), "netDebt": None if not nd else round(nd["netDebt"]),
            "dilutionBasis": dil_basis, **check}


SPLIT = "2023-01-01"
CLEAN6 = ("2024-03-31", "2024-09-30", "2024-12-31", "2025-03-31", "2025-09-30", "2025-12-31")
PARTS = (("2019-2022", lambda r: r["visible"] < SPLIT), ("2023-2025", lambda r: r["visible"] >= SPLIT))


def cheapest_third(rows: list[dict]) -> list[dict]:
    """At each date, the third of companies with a revenue basis that trade at the lowest price/sales."""
    out = []
    for day in sorted({r["visible"] for r in rows}):
        ranked = sorted((r for r in rows if r["visible"] == day and r.get("method") == "scenario" and r.get("revenueBasis")),
                        key=lambda r: r["marketCap"] / r["revenueBasis"])
        out += ranked[:len(ranked) // 3]
    return out


INDUSTRY_PS = {"Drugs (Biotechnology)": 7.31, "Healthcare Products": 4.36, "Hospitals/Healthcare Facilities": 1.08,
               "Healthcare Support Services": 0.37, "Heathcare Information and Technology": 4.7}   # Damodaran, January 2026
NO_AI_PREMIUM = ("Hospitals/Healthcare Facilities", "Healthcare Support Services")


def industry_v2(sic: int | None) -> str:
    """v2 (pre-registered 2026-12-16): industry from the SEC SIC code."""
    if sic is None:
        return "Heathcare Information and Technology"
    if 2833 <= sic <= 2836 or sic == 8731:
        return "Drugs (Biotechnology)"
    if sic in (3826, 3851, 8071) or 3841 <= sic <= 3845:
        return "Healthcare Products"
    if 8000 <= sic <= 8099:
        return "Hospitals/Healthcare Facilities"
    if 6300 <= sic <= 6411:
        return "Healthcare Support Services"
    return "Heathcare Information and Technology"


def v2_inputs(basis: dict | None, sic: int | None, base_ps: float) -> tuple[dict | None, float, float, str]:
    """v2 basis and multiples: one-off revenue guard and industry multiples without an AI premium where none applies."""
    ind = industry_v2(sic)
    ind_ps = INDUSTRY_PS[ind]
    base, bear = (ind_ps, 0.75 * ind_ps) if ind in NO_AI_PREMIUM else (base_ps, ind_ps)
    if basis and basis.get("spike") and basis.get("ttm"):
        basis = {**basis, "basis": basis["ttm"], "basisKind": "TTM (one-off quarter)", "start": basis.get("fiscalYoy")}
    return basis, base, bear, ind


def sic_codes(ciks: list[str], agent: str) -> dict[str, int | None]:
    path = ROOT / "state/gate-backtest/sic.json"
    known = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    import fund_13f as f13
    for cik in ciks:
        if cik and cik not in known and agent:
            try:
                known[cik] = int(f13.get_json(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json", agent).get("sic") or 0) or None
            except Exception:
                continue
    path.write_text(json.dumps(known, indent=0), encoding="utf-8")
    return known


def cases(picks: list[dict], snaps: list[dict], k: int = 3) -> list[dict]:
    """The k best and k worst research-ready picks within the limit by 120-day excess, one per company (no hand-picking)."""
    gates = {(s["as_of"], c["ticker"]): c.get("gates") or {} for s in snaps for c in s["companies"]}
    rows = [r for r in picks if r["group"] == "research-ready" and r.get("status") == "ok" and r.get("inRange")
            and ((r.get("outcomes") or {}).get("120") or {}).get("excess") is not None]
    rows.sort(key=lambda r: -r["outcomes"]["120"]["excess"])
    def first(seq):
        seen, out = set(), []
        for r in seq:
            if r["ticker"] not in seen:
                seen.add(r["ticker"]); out.append(r)
        return out[:k]
    out = []
    for side, seq in (("best", rows), ("worst", rows[::-1])):
        for r in first(seq):
            g = gates.get((r["visible"], r["ticker"]), {})
            m = lambda v: "—" if v is None else f"{v / 1e6:,.0f} 百万美元"
            limit = (f"净现金法：净现金 {m(r.get('upperEquity'))}，市值 {m(r.get('marketCap'))}" if r.get("method") == "net cash" else
                     f"年化收入 {m(r.get('revenueBasis'))}（{r.get('basisKind')}，{r.get('basisPeriod')}），起始增速 {pct(r.get('start'))}，"
                     f"基准倍数 {r.get('basePs')} 倍，稀释 {pct(r.get('dilution'))}/年，净负债 {m(r.get('netDebt'))}；"
                     f"限价对应市值 {m(r.get('upperEquity'))}，当时市值 {m(r.get('marketCap'))}（低于限价 {pct(r.get('gap'))}）")
            out.append({"side": side, "ticker": r["ticker"], "visible": r["visible"], "aiQuote": ((g.get("ai") or {}).get("quote") or "")[:300],
                        "gates": "；".join(f"{k}={v.get('status')}" for k, v in (g.get("gates") or {}).items()),
                        "limitText": limit, "excess": r["outcomes"]["120"]["excess"],
                        "excess252": ((r["outcomes"].get("252") or {}) or {}).get("excess"), "drawdown": r.get("drawdown")})
    return out


def early_peer_multiple(multiples: dict, year: int, min_values: int = 3) -> float:
    """Early dates (2016-2018, amendment 2026-12-25, before any early result): two or three peers a year are too few for
    a yearly median, so pool every peer P/S from 2015 through the year; if fewer than three values, add later years
    until there are three."""
    early = sorted(int(y) for y in multiples if int(y) < 2019)
    vals = [r["ps"] for y in early if y <= year for r in (multiples[str(y)].get("peers") or {}).values()]
    for y in (y for y in early if y > year):
        if len(vals) >= min_values:
            break
        vals += [r["ps"] for r in (multiples[str(y)].get("peers") or {}).values()]
    return statistics.median(vals) if vals else 8.6


def peer_multiple(multiples: dict, as_of: str) -> float:
    """Peer median P/S known on the date: that year's June 30 value from June 30 on, else the year before (2026-12-16)."""
    year = int(as_of[:4]) if as_of[5:] >= "06-30" else int(as_of[:4]) - 1
    if as_of < "2019-01-01":
        return early_peer_multiple(multiples, year)
    known = sorted(int(y) for y in multiples if int(y) >= 2019 and (multiples[y] or {}).get("median"))  # frozen 2019+ rule
    if not known:
        return 8.6
    pick = max((y for y in known if y <= year), default=known[0])
    return multiples[str(pick)]["median"]


def pct(x):
    return "—" if x is None else f"{x:+.1%}"


def rate(x):
    return "—" if x is None else f"{x:.0%}"


def render(p: dict) -> str:
    g = p["groups"]
    lines = ["# 门槛 + 价格区间回测", "", f"生成时间：{p['generatedAt']}", "", p["method"], "", "## 结论", ""]
    rin, rout, sw = g["research-ready / in range"], g["research-ready / above range"], p["sameWindow"]
    lines += [f"- research-ready 且在区间内（Agent 会下单的）：{rin['n']} 次（{rin['companies']} 家），120 个交易日相对 XBI 中位数 {pct(rin['median'])}，"
              f"跑赢 {rate(rin['hit'])}，最大回撤中位数 {pct(rin['drawdown'])}。",
              f"- research-ready 但高于限价（Agent 会等待的）：{rout['n']} 次，中位数 {pct(rout['median'])}，跑赢 {rate(rout['hit'])}。",
              f"- 同期基金新建仓：{sw['n']} 次，中位数 {pct(sw['median'])}，跑赢 {rate(sw['hit'])}。",
              f"- 主检验（在区间内 vs 同期基金）p = {p['tests']['primary']['p']}；次要（在区间内 vs 高于限价）p = {p['tests']['secondary']['p']}。",
              f"- 算不出限价的：{p['coverage']['noData']} 次（缺股价、缺股数、缺增速、外币申报，或市值和股数对不上）。", "",
              "- 第一次运行后补了两条数据检查（不改规则）：多类股公司没有封面总股数时改用当季加权平均股数；市值低于 500 万美元或市销率不在 0.05–200 倍之间的视为股价和股数对不上，剔除（BBLNF、IBIO）。", "",
              "## 各组（120 个交易日；1 年）", "",
              "| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 | 1 年中位数 | 1 年跑赢 |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for k, v in g.items():
        y = p["year"][k]
        lines.append(f"| {k} | {v['n']} | {v['companies']} | {pct(v['median'])} | {rate(v['hit'])} | {pct(v['drawdown'])} | {pct(y['median'])} | {rate(y['hit'])} |")
    lines.append(f"| 同期基金新建仓 | {sw['n']} | {sw['companies']} | {pct(sw['median'])} | {rate(sw['hit'])} | {pct(sw['drawdown'])} | "
                 f"{pct(p['sameWindowYear']['median'])} | {rate(p['sameWindowYear']['hit'])} |")
    ab = p.get("ablation", {})
    names = {"others / in range": "其他公司（watch、reject、非 AI 医疗）在区间内", "all / in range": "只用价格区间：筛到的全部公司在区间内",
             "all / above range": "筛到的全部公司高于限价", "cheapest third by P/S": "最简单的基准：每个时点市销率最便宜的三分之一"}
    lines += ["", "## 门槛有没有增量", "", f"research-ready 在区间内 vs 其他在区间内的公司：p = {p['tests']['increment']['p']}。", "",
              "| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 | 1 年中位数 |", "|---|---:|---:|---:|---:|---:|---:|"]
    for k, v in ab.items():
        y = p["ablationYear"][k]
        lines.append(f"| {names[k]} | {v['n']} | {v['companies']} | {pct(v['median'])} | {rate(v['hit'])} | {pct(v['drawdown'])} | {pct(y['median'])} |")
    lines += ["", "## 两段时期（120 个交易日）", "", "| 组 | 2019–2022 样本 | 中位数 | 跑赢 | 2023–2025 样本 | 中位数 | 跑赢 |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for k, v in p.get("periods", {}).items():
        a, b = v["2019-2022"], v["2023-2025"]
        lines.append(f"| {names.get(k, k)} | {a['n']} | {pct(a['median'])} | {rate(a['hit'])} | {b['n']} | {pct(b['median'])} | {rate(b['hit'])} |")
    fr = p.get("fresh") or {}
    if fr:
        lines += ["", "## 新增时点（规则冻结后打分的全新检验）", "", f"已打分的新时点：{len(p.get('freshDates', []))} 个（{'、'.join(p.get('freshDates', [])) or '无'}）。", "",
                  "| 公式 | 在区间内 | 中位数 | 跑赢 | 高于限价 | 中位数 | 同期基金 | 中位数 | p（对基金） | p（对高于限价） |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for v, f in fr.items():
            fmt = lambda x: "—" if x is None else f"{x:.3f}"
            lines.append(f"| {v} | {f['in']['n']} | {pct(f['in']['median'])} | {rate(f['in']['hit'])} | {f['above']['n']} | {pct(f['above']['median'])} | "
                         f"{f['funds']['n']} | {pct(f['funds']['median'])} | {fmt(f['pFunds'])} | {fmt(f['pAbove'])} |")
    c6 = p.get("clean6") or {}
    if c6:
        fmt = lambda x: "—" if x is None else f"{x:.3f}"
        lines += ["", "## 干净检验：2024–2025 六个时点（v3 预注册于打分之前）", "",
                  f"已打分：{'、'.join(p.get('clean6Graded') or []) or '无'}。", "",
                  "| 公式 | 在区间内 | 中位数 | 跑赢 | 高于限价 | 中位数 | 同期基金 | 中位数 | p（对基金） | p（对高于限价） |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for v, f in c6.items():
            lines.append(f"| {v} | {f['in']['n']} | {pct(f['in']['median'])} | {rate(f['in']['hit'])} | {f['above']['n']} | {pct(f['above']['median'])} | "
                         f"{f['funds']['n']} | {pct(f['funds']['median'])} | {fmt(f['pFunds'])} | {fmt(f['pAbove'])} |")
    lines += ["", "## 案例：最好和最差各 3 家（规则选出，不挑）", "",
              "research-ready 且在限价以内的公司，按 120 个交易日超额排序，每家公司只取一次，取最好 3 家和最差 3 家。", ""]
    for c in p.get("cases", []):
        lines += [f"### {c['ticker']}（{c['visible']}，{'最好' if c['side'] == 'best' else '最差'}）", "",
                  f"- 当时的 AI 原文：{c.get('aiQuote') or '—'}",
                  f"- 门槛：{c.get('gates') or '—'}",
                  f"- 限价：{c.get('limitText')}",
                  f"- 之后 120 个交易日相对 XBI {pct(c.get('excess'))}，持有期最大回撤 {pct(c.get('drawdown'))}；1 年 {pct(c.get('excess252'))}。", ""]
    lines += ["", "## 每一次（research-ready）", "",
              "| 时点 | 公司 | 方法 | 年化收入（百万） | 起始增速 | 基准倍数 | 稀释 | 市值（百万） | 限价对应市值（百万） | 离限价 | 在区间 | 120 日超额 |",
              "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|"]
    m = lambda v: "—" if v is None else f"{v / 1e6:,.0f}"
    for r in sorted((r for r in p["picks"] if r["group"] == "research-ready"), key=lambda r: (r["visible"], r["ticker"])):
        x = ((r.get("outcomes") or {}).get("120") or {}).get("excess")
        lines.append(f"| {r['visible']} | {r['ticker']} | {r.get('method', r['status'])} | {m(r.get('revenueBasis'))} | {pct(r.get('start'))} | "
                     f"{r.get('basePs', '—')} | {pct(r.get('dilution'))} | {m(r.get('marketCap'))} | {m(r.get('upperEquity'))} | {pct(r.get('gap'))} | "
                     f"{'是' if r.get('inRange') else ('否' if r.get('status') == 'ok' else r.get('status'))} | {pct(x)} |")
    lines += ["", "说明：限价公式和今天的单子相同，但 Damodaran 行业表用的是今天的（轻微前视）；门槛回测本身也有前视偏差。样本小，只看方向。"]
    return "\n".join(lines) + "\n"


def main() -> None:
    import backtest_ledger as bl

    agent = os.getenv("SEC_USER_AGENT", "")
    snaps = [gb.load_snapshot(d) for d in gb.DATES if gb.snapshot_path(d).exists()]
    picks_in = [(s["as_of"], c) for s in snaps for c in s["companies"] if (c.get("gates") or {}).get("decision") in DECIDED]
    tickers = sorted({c["ticker"] for _, c in picks_in})
    px = closes_with_splits(tickers)
    multiples = json.loads((ROOT / "state/exit-multiple-history.json").read_text(encoding="utf-8"))["years"]
    sics = sic_codes(sorted({str(c.get("cik")) for _, c in picks_in if c.get("cik")}), agent)
    facts = {}
    picks = []
    for as_of, c in picks_in:
        if c["ticker"] not in facts:
            facts[c["ticker"]] = facts_for(c["ticker"], c.get("cik"), agent) if agent or (CACHE / f"companyfacts-{c['ticker']}.json").exists() else {}
        base_ps = peer_multiple(multiples, as_of)
        picks.append(evaluate_pick(c, as_of, facts[c["ticker"]], px.get(c["ticker"]), base_ps, sics.get(str(c.get("cik")))))
    prices = fh.prices(sorted(set(tickers)))
    avf.score(picks, prices)
    funds = json.loads(fh.STATE.read_text(encoding="utf-8"))["events"]
    avf.score(funds, prices)
    pick = lambda g, cond: [r for r in picks if r["group"] == g and r.get("status") == "ok" and cond(r)]
    sets = {"research-ready / in range": pick("research-ready", lambda r: r["inRange"]),
            "research-ready / above range": pick("research-ready", lambda r: not r["inRange"]),
            "watch / in range": pick("watch", lambda r: r["inRange"]),
            "watch / above range": pick("watch", lambda r: not r["inRange"])}
    window = avf.same_window([r for r in picks if r["group"] == "research-ready"], funds)
    a, b, c = fh.values(sets["research-ready / in range"]), fh.values(window), fh.values(sets["research-ready / above range"])
    p1, p2 = bl.permutation_p(a, b), bl.permutation_p(a, c)
    # Pre-registered 2026-12-16 (second set): what the gates add over the price range alone, and a plain cheap-on-sales screen.
    ok = [r for r in picks if r.get("status") == "ok"]
    ablation = {"others / in range": [r for r in ok if r["inRange"] and r["group"] != "research-ready"],
                "all / in range": [r for r in ok if r["inRange"]], "all / above range": [r for r in ok if not r["inRange"]],
                "cheapest third by P/S": cheapest_third(ok)}
    d = fh.values(ablation["others / in range"])
    p3 = bl.permutation_p(a, d)
    periods = {name: {part: avf.summary([r for r in rows if keep(r)]) for part, keep in PARTS}
               for name, rows in {**sets, **ablation, "same-window fund new positions": window}.items()}
    # The 18 quarterly dates graded after the rules were frozen: v1 (frozen) and v2 (pre-registered) side by side.
    new = [r for r in ok if r["visible"] in gb.NEW_DATES]
    fresh = {}
    for v, key in (("v1", "inRange"), ("v2", "inRangeV2"), ("v3", "inRangeV3")):
        rr_in = [r for r in new if r["group"] == "research-ready" and r.get(key)]
        rr_out = [r for r in new if r["group"] == "research-ready" and r.get(key) is False]
        win = avf.same_window([r for r in new if r["group"] == "research-ready"], funds)
        fresh[v] = {"in": avf.summary(rr_in), "above": avf.summary(rr_out), "funds": avf.summary(win),
                    "pFunds": bl.permutation_p(fh.values(rr_in), fh.values(win)), "pAbove": bl.permutation_p(fh.values(rr_in), fh.values(rr_out)),
                    "values": {"in": fh.values(rr_in), "above": fh.values(rr_out), "funds": fh.values(win)}}
    clean6 = {}
    six = [r for r in ok if r["visible"] in CLEAN6]
    for v, key in (("v1", "inRange"), ("v3", "inRangeV3")):
        rr_in = [r for r in six if r["group"] == "research-ready" and r.get(key)]
        rr_out = [r for r in six if r["group"] == "research-ready" and r.get(key) is False]
        win = avf.same_window([r for r in six if r["group"] == "research-ready"], funds)
        clean6[v] = {"in": avf.summary(rr_in), "above": avf.summary(rr_out), "funds": avf.summary(win),
                     "pFunds": bl.permutation_p(fh.values(rr_in), fh.values(win)), "pAbove": bl.permutation_p(fh.values(rr_in), fh.values(rr_out)),
                     "values": {"in": fh.values(rr_in), "above": fh.values(rr_out), "funds": fh.values(win)}}
    payload = {"clean6": clean6, "clean6Graded": sorted({r["visible"] for r in six if r["group"] != "incomplete"}),
               "generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[2].strip(),
               "groups": {k: avf.summary(v) for k, v in sets.items()}, "year": {k: avf.summary(v, 252) for k, v in sets.items()},
               "sameWindow": avf.summary(window), "sameWindowYear": avf.summary(window, 252),
               "coverage": {"picks": len(picks), "noData": sum(1 for r in picks if r.get("status") != "ok")},
               "ablation": {k: avf.summary(v) for k, v in ablation.items()}, "ablationYear": {k: avf.summary(v, 252) for k, v in ablation.items()},
               "periods": periods, "cases": cases(picks, snaps), "fresh": fresh,
               "freshDates": sorted({r["visible"] for r in new}),
               "tests": {"increment": {"p": None if p3 is None else round(p3, 4), "gated": a, "others": d},
                         "primary": {"p": None if p1 is None else round(p1, 4), "agent": a, "funds": b},
                         "secondary": {"p": None if p2 is None else round(p2, 4), "inRange": a, "aboveRange": c}},
               "picks": picks}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({k: {x: v[x] for x in ("n", "companies", "median", "hit")} for k, v in payload["groups"].items()}
                     | {"sameWindow": payload["sameWindow"]["median"], "p": [p1, p2, p3], "coverage": payload["coverage"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
