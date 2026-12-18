"""New SEC filings for the names we hold or have a ticket on, between daily runs.

Watched: today's buy / starter / wait tickets plus anything with a recorded real fill (outputs/real-fills.jsonl).
For each, the SEC submissions feed is read once; filings not seen before are classified by form and 8-K item, by
rule only (no model). An earnings 8-K's press release is read and its guidance direction checked with the order-ticket
rule, because a cut is an invalidation trigger. Alerts are only pointers to read the filing; nothing changes a ticket.

    SEC_USER_AGENT="Name email" python3 -I scripts/filing_alerts.py     -> state/filing-alerts.json, outputs/filing-alerts.md

The first run records what exists as already seen (and reports only the last 3 days), so later runs show only news.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beneficiary_mapper as mapper  # noqa: E402
import order_tickets as ot  # noqa: E402
import fund_match_cards as cards  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/filing-alerts.json"
REPORT = ROOT / "outputs/filing-alerts.md"
FIRST_RUN_DAYS = 3
KEEP_DAYS = 45

ITEMS = {   # 8-K item -> (label, level)
    "1.01": ("签订重大协议", "看"), "1.02": ("终止重大协议", "高"), "1.03": ("破产或接管", "高"),
    "2.01": ("完成收购或出售资产", "看"), "2.02": ("季报/业绩", "看"), "2.03": ("新增债务", "看"),
    "2.05": ("重组、裁员或退出业务", "高"), "2.06": ("重大减值", "高"), "3.01": ("退市或不符合上市标准通知", "高"),
    "3.02": ("未登记的股票发行", "看"), "3.03": ("股东权利变更", "看"), "4.01": ("更换审计师", "高"),
    "4.02": ("此前财报不可依赖", "高"), "5.01": ("控制权变更", "高"), "5.02": ("高管或董事变动", "高"),
    "5.07": ("股东大会投票结果", "低"), "7.01": ("公开披露（Reg FD）", "低"), "8.01": ("其他事项", "看"), "9.01": ("附件", "低"),
}
FORMS = {   # form prefix -> (label, level)
    "NT 10": ("财报延迟提交", "高"), "S-3": ("储架注册（可能增发）", "看"), "S-1": ("注册发行", "看"),
    "424B": ("发行说明书（增发或出售）", "看"), "SC 13D": ("5% 以上主动持股", "看"), "SC 13G": ("5% 以上被动持股", "低"),
    "10-Q": ("季报", "看"), "10-K": ("年报", "看"), "20-F": ("外国公司年报", "看"), "DEF 14A": ("股东大会委托书", "低"),
    "25": ("申请退市", "高"), "15": ("终止注册", "高"),
}
RANK = {"高": 0, "中": 1, "看": 1, "低": 2}


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def watched() -> dict[str, str]:
    """ticker -> why it is watched."""
    out = {}
    for t in load(ROOT / "state/order-tickets.json", {}).get("tickets", []):
        if t.get("action") in ("buy", "starter", "wait"):
            out[t["ticker"].upper()] = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待"}[t["action"]]
    try:
        for line in (ROOT / "outputs/real-fills.jsonl").read_text(encoding="utf-8").splitlines():
            if line.strip():
                out[json.loads(line)["ticker"].upper()] = "真实持仓"
    except (OSError, ValueError, KeyError):
        pass
    for c in load(ROOT / "state/fund-match-cards.json", {}).get("cards", []):
        out.setdefault(c["ticker"].upper(), "research-ready")
    return out


def classify(form: str, items: str) -> tuple[str, str]:
    if form.startswith(("8-K", "6-K")):
        codes = re.findall(r"\d\.\d\d", items or "")
        known = [ITEMS[c] for c in codes if c in ITEMS and c != "9.01"] or ([("外国公司公告", "看")] if form.startswith("6-K") else [("8-K", "看")])
        level = min((lv for _, lv in known), key=RANK.get)
        return "、".join(dict.fromkeys(lbl for lbl, _ in known)), level
    if form in ("4", "4/A", "3", "5"):
        return "内部人交易申报", "低"
    if form in ("144", "144/A"):
        return "内部人拟出售股票（Form 144）", "低"
    for prefix, (label, level) in FORMS.items():
        if form.startswith(prefix):
            return label, level
    return form, "低"


def guidance(cik: int, accession: str, agent: str, fetch_json=mapper.http_json, fetch_text=mapper.http_text,
             primary: str | None = None) -> dict | None:
    """Press-release exhibits first (ex99, exhibit99), then the main document (a 6-K often carries the release in its
    body). One unreadable file does not stop the others."""
    base = f"https://www.sec.gov/Archives/edgar/data/{cik}/{accession}"
    try:
        items = [i["name"] for i in fetch_json(base + "/index.json", agent)["directory"]["item"]]
    except Exception:
        items = []
    names = [n for n in items if re.search(r"ex(?:hibit)?[-_a-z]{0,3}99", n, re.I) and n.endswith((".htm", ".html"))]
    if primary and primary not in names:
        names.append(primary)
    for name in names:
        try:
            g = ot.guidance_from_text(html.unescape(re.sub(r"<[^>]+>", " ", fetch_text(f"{base}/{name}", agent))))
        except Exception:
            continue
        if g:
            return {**g, "url": f"{base}/{name}"}
    return None


def scan(names: dict, state: dict, agent: str, today: date, fetch_json=mapper.http_json, fetch_text=mapper.http_text) -> list[dict]:
    mapping = load(ROOT / "state/sec-company-tickers.json", {})
    ciks = {v.get("ticker", "").upper(): int(v["cik_str"]) for v in mapping.values() if v.get("ticker")}
    seen = state.setdefault("seen", {})
    cutoff = (today - timedelta(days=KEEP_DAYS)).isoformat()
    for t in list(seen):     # {accession: filing date}; older lists are migrated, old and unwatched entries dropped
        if isinstance(seen[t], list):
            seen[t] = {a: today.isoformat() for a in seen[t]}
        seen[t] = {a: d for a, d in seen[t].items() if d >= cutoff}
        if t not in names or not seen[t]:
            seen.pop(t)
    new = []
    for ticker, why in sorted(names.items()):
        cik = ciks.get(ticker)
        if cik is None:
            continue
        try:
            recent = fetch_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", agent)["filings"]["recent"]
        except Exception:
            continue
        first = ticker not in seen
        known = dict(seen.get(ticker, {}))
        for i, form in enumerate(recent.get("form", [])):
            acc = recent["accessionNumber"][i]
            day = recent["filingDate"][i]
            if acc in known or day < (today - timedelta(days=KEEP_DAYS)).isoformat():
                continue
            known[acc] = day
            if first and day < (today - timedelta(days=FIRST_RUN_DAYS)).isoformat():
                continue
            items = (recent.get("items") or [""] * (i + 1))[i] if i < len(recent.get("items") or []) else ""
            label, level = classify(form, items)
            row = {"ticker": ticker, "why": why, "form": form, "items": items, "date": day, "accession": acc,
                   "label": label, "level": level,
                   "url": f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{recent['primaryDocument'][i]}"}
            if form.startswith(("8-K", "6-K")) and ("2.02" in items or form.startswith("6-K")):
                g = guidance(cik, acc.replace("-", ""), agent, fetch_json, fetch_text, recent["primaryDocument"][i])
                if g:
                    row["guidance"] = g
                    if g["direction"] == "lowered":
                        row["level"], row["label"] = "高", row["label"] + "；下调全年指引（认错条件）"
                    elif g["direction"] == "withdrawn":
                        row["level"], row["label"] = "高", row["label"] + "；撤回全年指引（需人工复核）"
            new.append(row)
        seen[ticker] = known
        time.sleep(0.12)
    return new


def scan_fund_filings(names, state, today, filings):
    seen = state.setdefault("fundSeen", {})
    cutoff = (today - timedelta(days=KEEP_DAYS)).isoformat()
    first = not state.get("fundSeenInitialized", False)
    seen = {k: v for k, v in seen.items() if v >= cutoff}
    out = []
    for row in filings:
        ticker, day = row.get("ticker", "").upper(), row.get("filed", "")
        form = row.get("form", "").upper()
        fund = cards.fund_name(row.get("specialistFund"), row.get("reportingPerson"), *(row.get("otherReportingPersons") or []))
        key = row.get("accession") or row.get("url")
        if ticker not in names or fund not in cards.fh.TOP5 or not re.fullmatch(r"(?:SC|SCHEDULE) 13[DG](?:/A)?", form) or not key or not cutoff <= day <= today.isoformat():
            continue
        if key not in seen and (not first or day >= (today - timedelta(days=FIRST_RUN_DAYS)).isoformat()):
            out.append({"ticker": ticker, "why": names[ticker], "form": form, "items": "", "date": day,
                        "accession": key, "label": "顶级基金持股 5% 申报", "level": "中", "url": row.get("url")})
        seen[key] = day
    state["fundSeen"] = seen
    state["fundSeenInitialized"] = True
    return out


def render(alerts: list[dict], checked: str, names: dict) -> str:
    lines = ["# SEC 新文件提醒", "",
             f"检查时间：{checked}。关注 {len(names)} 家（买入、试探仓、等待的单子和真实持仓）。只按表格类型和 8-K 条目分类，"
             "季报会读新闻稿判断指引方向；提醒只说明该去读哪份文件，不改动单子。", ""]
    recent = sorted(alerts, key=lambda a: (a["date"], -RANK[a["level"]]), reverse=True)
    if not recent:
        return "\n".join(lines + [f"近 {KEEP_DAYS} 天没有新文件。"]) + "\n"
    lines += ["| 日期 | 公司 | 关注原因 | 级别 | 文件 | 内容 |", "|---|---|---|---|---|---|"]
    for a in recent:
        what = a["label"] + (f"（原文：{a['guidance']['quote'][:120]}）" if a.get("guidance") else "")
        lines.append(f"| {a['date']} | {a['ticker']} | {a['why']} | {a['level']} | [{a['form']}]({a['url']}) | {what} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    agent = os.environ.get("SEC_USER_AGENT")
    if not agent:
        raise SystemExit("SEC_USER_AGENT is required; nothing was run.")
    today = date.today()
    names = watched()
    state = load(STATE, {})
    new = scan(names, state, agent, today)
    fund_new = scan_fund_filings(names, state, today, load(ROOT / "state/institutional-ownership.json", {}).get("filings", []))
    fund_accessions = {a["accession"] for a in fund_new}
    new = [a for a in new if a["accession"] not in fund_accessions] + fund_new
    cutoff = (today - timedelta(days=KEEP_DAYS)).isoformat()
    checked = datetime.now(timezone.utc).isoformat(timespec="seconds")
    state["alerts"] = [a for a in state.get("alerts", []) if a["date"] >= cutoff] + new
    state["checkedAt"] = checked
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(state["alerts"], checked, names), encoding="utf-8")
    high = [a for a in new if a["level"] == "高"]
    print(f"{len(new)} new filings, {len(high)} high")
    for a in high:
        print(f"HIGH {a['date']} {a['ticker']} {a['form']} {a['label']} {a['url']}")


def _deadline(*_args) -> None:
    # A stalled SEC connection (bytes trickling under the per-read timeout) once held a run for 90 minutes.
    # State is written only after the scan, so stopping here keeps the last results.
    raise SystemExit(f"Stopped after {RUN_LIMIT_S}s without finishing; last alerts kept.")


RUN_LIMIT_S = 600

if __name__ == "__main__":
    import signal

    signal.signal(signal.SIGALRM, _deadline)
    signal.alarm(RUN_LIMIT_S)
    main()
