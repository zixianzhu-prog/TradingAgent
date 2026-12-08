"""FDA recalls (openFDA enforcement reports) for the names we hold, have a ticket on, or keep in the deep-review
queue. A Class I recall (reasonable probability of serious harm) on a device or drug company is a thesis risk.
Idea borrowed from open-source biotech catalyst monitors that read openFDA.

  openFDA device and drug enforcement endpoints, recalling firm = the company's name (legal suffix removed),
  report date in the last 365 days. Free public API, no key; a generic client name is sent, never the SEC contact.
  Class I -> 高, Class II -> 中, Class III -> 低. The firm-name match can catch a different firm with a similar
  name: every row links to the FDA record for a person to check.

    python3 -I scripts/fda_recalls.py      -> state/fda-recalls.json, outputs/fda-recalls.md
"""
from __future__ import annotations

import json
import re
import ssl
import time
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/fda-recalls.json"
REPORT = ROOT / "outputs/fda-recalls.md"
AGENT = "ai-medicine-research-agent/1.0"
LEVEL = {"Class I": "高", "Class II": "中", "Class III": "低"}
SUFFIX = re.compile(r",?\s+\b(?:inc|incorporated|corp|corporation|co|company|ltd|limited|plc|n\.?v|s\.?a|ag|holdings?|group)\b\.?", re.I)
DAYS = 365


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


GENERIC_TAIL = re.compile(r"\s+(?:technologies|technology|ai|pharmaceuticals?|sa)$", re.I)


def firm_name(company: str) -> str:
    """'GE HealthCare Technologies Inc.' -> 'GE HealthCare' (FDA lists 'GE Healthcare, LLC'): legal suffixes and a
    generic last word are dropped so the phrase search matches the firm's recall filings."""
    name = SUFFIX.sub("", company or "").strip(" ,.")
    name = re.sub(r"\s+", " ", name)
    while GENERIC_TAIL.search(name) and len(name.split()) > 1:
        name = GENERIC_TAIL.sub("", name)
    return name


def get(url: str, opener=None) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": AGENT})
    if opener:
        return opener(req)
    ctx = ssl.create_default_context(cafile="/etc/ssl/cert.pem") if Path("/etc/ssl/cert.pem").exists() else None
    try:
        with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as exc:
        if exc.code == 404:      # openFDA answers "no matches" with 404
            return {"results": []}
        raise


def recalls(firm: str, since: date, today: date, opener=None) -> list[dict]:
    out = []
    for kind in ("device", "drug"):
        q = f'recalling_firm:"{firm}" AND report_date:[{since:%Y%m%d} TO {today:%Y%m%d}]'
        url = f"https://api.fda.gov/{kind}/enforcement.json?" + urllib.parse.urlencode({"search": q, "limit": 100})
        for r in get(url, opener).get("results", []):
            out.append({"kind": kind, "date": f"{r['report_date'][:4]}-{r['report_date'][4:6]}-{r['report_date'][6:8]}",
                        "classification": r.get("classification"), "level": LEVEL.get(r.get("classification"), "低"),
                        "status": r.get("status"), "firm": r.get("recalling_firm"), "product": (r.get("product_description") or "")[:200],
                        "reason": (r.get("reason_for_recall") or "")[:240], "id": r.get("recall_number"),
                        "url": f"https://api.fda.gov/{kind}/enforcement.json?search=recall_number:%22{urllib.parse.quote(r.get('recall_number') or '')}%22"})
        time.sleep(0.3)
    return out


def watched() -> dict[str, str]:
    flt = load(ROOT / "state/candidate-filter.json", {})
    companies = flt.get("companies") or {}
    names = {t: (companies.get(t) or {}).get("company") for t in flt.get("deepReview", [])}
    for t in load(ROOT / "state/order-tickets.json", {}).get("tickets", []):
        if t.get("action") in ("buy", "starter", "wait"):
            names[t["ticker"]] = (companies.get(t["ticker"]) or {}).get("company") or t.get("company")
    return {t: n for t, n in names.items() if n}


def render(rows: dict, generated: str) -> str:
    lines = ["# FDA 召回（openFDA 执法报告）", "",
             f"生成：{generated}。单子和深审队列公司，近 {DAYS} 天。按召回公司名称匹配（同名或相近名称可能不是同一家，请点开核对）。"
             "一级召回（可能造成严重伤害）为\"高\"，二级为\"中\"，三级为\"低\"。召回只是提醒读原文，单子不会因此自动改变。", ""]
    flat = [dict(r, ticker=t) for t, rs in rows.items() for r in rs]
    if not flat:
        return "\n".join(lines + ["近一年没有匹配到召回记录。"]) + "\n"
    order = {"高": 0, "中": 1, "低": 2}
    lines += ["| 日期 | 公司 | 级别 | 类别 | 状态 | 产品 | 原因 | 记录 |", "|---|---|---|---|---|---|---|---|"]
    for r in sorted(flat, key=lambda r: (order[r["level"]], r["date"]), reverse=False)[:80]:
        lines.append(f"| {r['date']} | {r['ticker']} | {r['level']}（{r['classification']}） | {'器械' if r['kind'] == 'device' else '药品'} | {r['status']} | "
                     f"{r['product'][:90].replace('|', '/')} | {r['reason'][:120].replace('|', '/')} | [{r['id']}]({r['url']}) |")
    return "\n".join(lines) + "\n"


def main() -> None:
    today = date.today()
    since = today - timedelta(days=DAYS)
    rows, errors = {}, []
    for ticker, company in sorted(watched().items()):
        try:
            found = recalls(firm_name(company), since, today)
        except Exception as exc:
            errors.append(f"{ticker}: {str(exc)[:80]}")
            continue
        if found:
            rows[ticker] = found
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.write_text(json.dumps({"generatedAt": generated, "days": DAYS, "companies": rows, "errors": errors}, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(rows, generated), encoding="utf-8")
    print(json.dumps({t: {lv: sum(r["level"] == lv for r in rs) for lv in ("高", "中", "低")} for t, rs in rows.items()} | {"errors": len(errors)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
