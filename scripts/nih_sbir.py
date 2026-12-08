"""New field -> new company -> money, government side: NIH SBIR/STTR awards for AI in medicine (NIH RePORTER).

Small companies often win SBIR/STTR grants before they raise private money, so these awards find AI-medicine
companies earlier than Form D does. Idea borrowed from open-source catalyst monitors that read NIH RePORTER.

  1. NIH RePORTER project search (free public API, no key; a generic client name is sent, never the SEC contact):
     SBIR/STTR activity codes (R41-R44, U44, SB1), this and last fiscal year, title or abstract naming AI, machine
     learning, deep learning or a large language model.
  2. Grouped by company: total awarded, Phase I vs Phase II (Phase II follows a successful Phase I and is larger),
     project titles, principal investigators, NIH institute.
  3. Joined to what we already track: the company's Form D raise (state/form-d-radar.json, normalized name), a
     principal investigator who is one of our key people (state/key-people.json, full name), and companies already
     on our lists. Same-name matches need a person to confirm.

    python3 -I scripts/nih_sbir.py        -> state/nih-sbir.json, outputs/nih-sbir.md
"""
from __future__ import annotations

import json
import re
import ssl
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/nih-sbir.json"
REPORT = ROOT / "outputs/nih-sbir.md"
API = "https://api.reporter.nih.gov/v2/projects/search"
AGENT = "ai-medicine-research-agent/1.0"
CODES = ["R41", "R42", "R43", "R44", "U44", "SB1"]
PHASE2 = {"R42", "R44", "U44", "SB1"}
TERMS = ['"artificial intelligence"', '"machine learning"', '"deep learning"', '"large language model"']
FIELDS = ["ApplId", "ProjectTitle", "Organization", "AwardAmount", "FiscalYear", "ContactPiName", "ProjectStartDate",
          "ActivityCode", "AgencyIcAdmin", "ProjectNum"]
SUFFIX = re.compile(r"\b(?:inc|llc|corp|corporation|co|company|ltd|limited|lp|pbc|technologies|technology|therapeutics|bio|labs?|health)\b\.?", re.I)


def norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", SUFFIX.sub(" ", (name or "").lower())).strip()


def post(body: dict, opener=None) -> dict:
    req = urllib.request.Request(API, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": AGENT})
    if opener:
        return opener(req)
    ctx = ssl.create_default_context(cafile="/etc/ssl/cert.pem") if Path("/etc/ssl/cert.pem").exists() else None
    with urllib.request.urlopen(req, timeout=40, context=ctx) as r:
        return json.loads(r.read())


def fetch(years: list[int], opener=None) -> list[dict]:
    rows, seen = [], set()
    for term in TERMS:
        offset = 0
        while offset < 2000:
            body = {"criteria": {"fiscal_years": years, "activity_codes": CODES,
                                 "advanced_text_search": {"operator": "and", "search_field": "projecttitle,abstracttext", "search_text": term}},
                    "include_fields": FIELDS, "offset": offset, "limit": 500}
            data = post(body, opener)
            page = data.get("results", [])
            for r in page:
                if r.get("appl_id") not in seen:
                    seen.add(r.get("appl_id"))
                    rows.append(r)
            offset += len(page)
            if not page or offset >= data.get("meta", {}).get("total", 0):
                break
    return rows


def group(rows: list[dict]) -> list[dict]:
    out = {}
    for r in rows:
        org = (r.get("organization") or {})
        name = org.get("org_name") or "?"
        c = out.setdefault(name, {"company": name, "state": org.get("org_state"), "city": org.get("org_city"), "total": 0.0,
                                  "phase2": 0, "phase1": 0, "projects": [], "pis": set(), "institutes": set(), "firstYear": 9999})
        c["total"] += float(r.get("award_amount") or 0)
        code = r.get("activity_code") or ""
        c["phase2" if code in PHASE2 else "phase1"] += 1
        c["firstYear"] = min(c["firstYear"], int(r.get("fiscal_year") or 9999))
        c["projects"].append({"title": r.get("project_title"), "year": r.get("fiscal_year"), "code": code, "amount": r.get("award_amount"),
                              "url": f"https://reporter.nih.gov/project-details/{r.get('appl_id')}"})
        if r.get("contact_pi_name"):
            c["pis"].add(re.sub(r"\s+", " ", r["contact_pi_name"]).strip().title())
        ic = (r.get("agency_ic_admin") or {}).get("abbreviation")
        if ic:
            c["institutes"].add(ic)
    rows = []
    for c in out.values():
        c["pis"], c["institutes"] = sorted(c["pis"]), sorted(c["institutes"])
        c["projects"].sort(key=lambda p: -(p["amount"] or 0))
        rows.append(c)
    return sorted(rows, key=lambda c: (-c["phase2"], -c["total"]))


def pi_key(name: str) -> str:
    """'SMITH, JOHN A' or 'John A. Smith' -> 'john smith' (first and last name only)."""
    name = name.strip()
    if "," in name:
        last, first = name.split(",", 1)
        name = f"{first.strip()} {last.strip()}"
    parts = [p for p in re.split(r"[\s.]+", name.lower()) if len(p) > 1]
    return f"{parts[0]} {parts[-1]}" if len(parts) >= 2 else ""


def join(companies: list[dict], form_d: list[dict], people: dict, tracked: set[str]) -> None:
    fd = {norm(f.get("company") or f.get("name") or ""): f for f in form_d}
    idx = {}
    for t, c in people.items():
        for p in c.get("people", []):
            k = pi_key(p.get("name", ""))
            if k:
                idx.setdefault(k, []).append({"ticker": t, "person": p["name"], "title": p.get("title")})
    for c in companies:
        n = norm(c["company"])
        hit = fd.get(n)
        c["formD"] = {"sold": hit.get("sold") or hit.get("totalAmountSold"), "url": hit.get("url")} if hit else None
        c["trackedPeople"] = [m for pi in c["pis"] for m in idx.get(pi_key(pi), [])]
        c["onOurList"] = n in tracked


def render(companies: list[dict], years: list[int], generated: str) -> str:
    p2 = [c for c in companies if c["phase2"]]
    lines = ["# NIH SBIR/STTR：AI 医疗的小公司拿到的政府资助", "",
             f"生成：{generated}。来源：NIH RePORTER 公开接口（财年 {years[0]}–{years[-1]}，SBIR/STTR 资助，标题或摘要提到人工智能、机器学习、深度学习或大语言模型）。"
             f"共 {len(companies)} 家公司，其中拿到二期资助的 {len(p2)} 家。二期资助要先通过一期验证，金额也更大，是更强的信号。"
             "小公司常在私募融资之前先拿到 SBIR，所以这里比 Form D 更早。和 Form D、我们追踪的核心人物、已有名单按名称对接，同名需人工确认。", "",
             "| 公司 | 所在地 | 二期/一期 | 资助合计（美元） | 首次财年 | NIH 机构 | 负责人 | 对接 | 金额最大的项目 |", "|---|---|---:|---:|---:|---|---|---|---|"]
    for c in companies[:60]:
        tags = []
        if c.get("formD"):
            tags.append("Form D 已融资" + (f" ${float(c['formD']['sold']) / 1e6:,.1f}M" if c["formD"].get("sold") else ""))
        if c.get("trackedPeople"):
            tags.append("核心人物：" + "、".join(f"{m['person']}（{m['ticker']}）" for m in c["trackedPeople"]))
        if c.get("onOurList"):
            tags.append("已在名单")
        top = c["projects"][0]
        lines.append(f"| {c['company']} | {c.get('city') or ''} {c.get('state') or ''} | {c['phase2']}/{c['phase1']} | {c['total']:,.0f} | {c['firstYear']} | "
                     f"{'、'.join(c['institutes'])} | {'、'.join(c['pis'][:2])} | {'；'.join(tags) or '—'} | [{(top['title'] or '')[:70]}]({top['url']}) |")
    return "\n".join(lines) + "\n"


def main() -> None:
    fy = date.today().year + (1 if date.today().month >= 10 else 0)     # the NIH fiscal year starts in October
    years = [fy - 2, fy - 1, fy]
    companies = group(fetch(years))
    form_d = json.loads((ROOT / "state/form-d-radar.json").read_text()).get("filings", []) if (ROOT / "state/form-d-radar.json").exists() else []
    people = json.loads((ROOT / "state/key-people.json").read_text()).get("companies", {}) if (ROOT / "state/key-people.json").exists() else {}
    flt = json.loads((ROOT / "state/candidate-filter.json").read_text()) if (ROOT / "state/candidate-filter.json").exists() else {}
    tracked = {norm(c.get("company") or "") for c in (flt.get("companies") or {}).values()} - {""}
    join(companies, form_d if isinstance(form_d, list) else [], people if isinstance(people, dict) else {}, tracked)
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.write_text(json.dumps({"generatedAt": generated, "fiscalYears": years, "companies": companies}, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(companies, years, generated), encoding="utf-8")
    print(json.dumps({"companies": len(companies), "phase2": sum(1 for c in companies if c["phase2"]),
                      "formD": sum(1 for c in companies if c.get("formD")), "trackedPeople": sum(1 for c in companies if c.get("trackedPeople"))}))


if __name__ == "__main__":
    main()
