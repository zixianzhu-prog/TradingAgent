"""Why did the fund buy? The fund's and the company's own words, quoted, no model.

Two sources, both rule-based and quoted exactly:
- Schedule 13D Item 4 ("Purpose of Transaction"), from the raw 13D XML of the active filings the agent tracks
  (state/institutional-ownership.json). Amendments often leave Item 4 unchanged and omit it; those are counted.
  Labels by wording: financing participation, board seat, activist, or investment purposes only.
- The company's own financing announcements: for every fund holding one of our research-ready companies (match cards),
  the 8-K exhibits 99 and the 424B4 prospectus filed in or up to 30 days before the fund's entry quarter, searched for
  sentences naming the fund (e.g. "led by RA Capital", "have indicated an interest in purchasing").
Funds that only file 13F give no reasons; that gap is reported, not filled.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/fund_why.py
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import fund_13f as f13  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/fund-why.json"
REPORT = ROOT / "outputs/fund-why.md"
SHORT = {"RA Capital Management": "RA Capital", "Baker Bros. Advisors": "Baker Bros", "Perceptive Advisors": "Perceptive",
         "RTW Investments": "RTW", "Cormorant Asset Management": "Cormorant", "Rock Springs Capital": "Rock Springs",
         "Deerfield Management": "Deerfield", "Casdin Capital": "Casdin", "OrbiMed Advisors": "OrbiMed", "Redmile Group": "Redmile",
         "TCG Crossover Management": "TCG Crossover", "Vivo Capital": "Vivo Capital", "EcoR1 Capital": "EcoR1", "Venrock": "Venrock",
         "Boxer Capital": "Boxer", "Fairmount Funds Management": "Fairmount", "Logos Global Management": "Logos",
         "Commodore Capital": "Commodore", "Avoro Capital": "Avoro", "Samsara BioCapital": "Samsara", "Great Point Partners": "Great Point",
         "Octagon Capital": "Octagon", "Ally Bridge Group": "Ally Bridge", "Vestal Point Capital": "Vestal Point",
         "Darwin Global Management": "Darwin", "Viking Global Investors": "Viking", "Adage Capital": "Adage"}
LABELS = (("financing participation", r"securities purchase agreement|private placement|subscription agreement|underwritten (public )?offering|pre-funded warrant"),
          ("board seat", r"\bboard of directors\b.*\b(appoint|designat|serve|elect)|\bdesignee\b|\bdirector\b of the issuer"),
          ("activist", r"strategic alternatives|nominat\w+ .*director|proxy|change (in|of) (the )?(board|management)|engage .* (management|board)"),
          ("investment purposes only", r"investment purposes"))


def text_of(raw: str) -> str:
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", raw)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def sentences_naming(text: str, name: str, limit: int = 3) -> list[str]:
    out = []
    for s in re.split(r"(?<=[.;])\s+(?=[A-Z])", text):
        if name.lower() in s.lower() and 30 <= len(s) <= 600:
            out.append(s.strip())
        if len(out) >= limit:
            break
    return out


RELATION = (("fund's own words", r"\b(said|added|commented|stated)\b|chief investment officer|managing partner\W.*:"),
            ("SPAC sponsor", r"special purpose acquisition|blank check|business combination|sponsor"),
            ("board seat", r"board of directors|member of our board|director"),
            ("lender", r"term loan|credit agreement|lenders?\b|royalty"),
            ("private placement investor", r"\bPIPE\b|private placement|subscription agreement"),
            ("pre-IPO investor", r"preferred stock|series [a-f]\b|raised .* from .*investors|leading investors"),
            ("IPO interest", r"indicated an interest"))


def relation(quotes: list[dict]) -> list[str]:
    found = []
    for name, pat in RELATION:
        if any(re.search(pat, q["quote"], re.I) for q in quotes):
            found.append(name)
    return found


def label(purpose: str) -> list[str]:
    found = [name for name, pat in LABELS if re.search(pat, purpose, re.I)]
    return found or ["other"]


def item4(url: str, agent: str) -> str | None:
    raw_url = re.sub(r"/xsl[^/]+/", "/", url)
    raw = f13.get_text(raw_url, agent)
    m = re.search(r"<item4>(.*?)</item4>", raw, re.S)
    return text_of(m.group(1)) if m else None


def filing_docs(cik: int, acc: str, agent: str) -> list[str]:
    idx = f13.get_json(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/index.json", agent)
    return [i["name"] for i in idx.get("directory", {}).get("item", []) if i["name"].lower().endswith((".htm", ".html", ".txt"))]


def financing_quotes(cik: int, fund: str, period: str, agent: str) -> list[dict]:
    name = SHORT.get(fund, fund.split()[0])
    subs = f13.get_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", agent)
    r = subs.get("filings", {}).get("recent", {})
    end = date.fromisoformat(period)
    start = (end - timedelta(days=122)).isoformat()
    out = []
    for form, filed, acc, doc in zip(r.get("form", []), r.get("filingDate", []), r.get("accessionNumber", []), r.get("primaryDocument", [])):
        if not (start < filed <= period and form in ("8-K", "424B4", "424B3", "424B5")):
            continue
        try:
            names = [doc] if form != "8-K" else [n for n in filing_docs(cik, acc, agent) if re.search(r"ex-?99", n, re.I)]
        except Exception:
            continue
        for n in names[:3]:
            url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{n}"
            try:
                hits = sentences_naming(text_of(f13.get_text(url, agent)), name)
            except Exception:
                continue
            for h in hits:
                if any(h[:120] == o["quote"][:120] for o in out):
                    continue
                out.append({"form": form, "filed": filed, "url": url, "quote": h[:500],
                            "led": bool(re.search(r"\bled by\b|\blead investor\b|\bco-led\b", h, re.I)),
                            "ipoInterest": bool(re.search(r"indicated an interest", h, re.I))})
        if len(out) >= 4:
            break
    return out


def main() -> None:
    agent = os.getenv("SEC_USER_AGENT", "")
    if "@" not in agent:
        sys.exit("Set SEC_USER_AGENT with your contact email (SEC fair-access policy).")
    io = json.loads((ROOT / "state/institutional-ownership.json").read_text(encoding="utf-8"))
    thirteen_d = []
    for f in io.get("filings", []):
        if "13D" not in f["form"]:
            continue
        try:
            purpose = item4(f["url"], agent)
        except Exception:
            purpose = None
        thirteen_d.append({"ticker": f["ticker"], "form": f["form"], "filed": f["filed"], "filer": f["reportingPerson"],
                           "specialistFund": f.get("specialistFund"), "url": f["url"], "purpose": (purpose or "")[:900] or None,
                           "labels": label(purpose) if purpose else []})
    cards = json.loads((ROOT / "state/fund-match-cards.json").read_text(encoding="utf-8")).get("cards", [])
    tick = f13.get_json("https://www.sec.gov/files/company_tickers.json", agent)
    cik_of = {v["ticker"].upper(): int(v["cik_str"]) for v in tick.values()}
    financing = []
    for c in cards:
        for r in c["funds"]:
            if not r.get("entryPeriod") or not cik_of.get(c["ticker"]):
                continue
            quotes = financing_quotes(cik_of[c["ticker"]], r["fund"], r["entryPeriod"], agent)
            financing.append({"ticker": c["ticker"], "fund": r["fund"], "entryPeriod": r["entryPeriod"], "route": r.get("route"),
                              "relation": relation(quotes), "quotes": quotes})
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[1].strip(),
               "thirteenD": thirteen_d, "financing": financing,
               "summary": {"thirteenD": len(thirteen_d), "withItem4": sum(1 for x in thirteen_d if x["purpose"]),
                           "labels": {k: sum(1 for x in thirteen_d if k in x["labels"]) for k, _ in LABELS},
                           "entries": len(financing), "entriesQuoted": sum(1 for x in financing if x["quotes"]),
                           "led": sum(1 for x in financing if any(q["led"] for q in x["quotes"]))}}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"]))


REL_ZH = {"fund's own words": "基金原话", "SPAC sponsor": "SPAC 发起人", "board seat": "董事会席位", "lender": "贷款方",
          "private placement investor": "私募投资人", "pre-IPO investor": "上市前投资人", "IPO interest": "表示有意认购 IPO"}
LABEL_ZH = {"financing participation": "参与融资", "board seat": "进董事会", "activist": "积极股东", "investment purposes only": "仅为投资", "other": "其他"}


def render(p: dict) -> str:
    s = p["summary"]
    lines = ["# 基金为什么买：原文", "", f"生成时间：{p['generatedAt']}", "", p["method"], "", "## 结论", "",
             f"- 13D 共 {s['thirteenD']} 份，写了第 4 项（交易目的）的 {s['withItem4']} 份："
             + "、".join(f"{LABEL_ZH[k]} {v}" for k, v in s["labels"].items()) + "。",
             f"- 对照卡里能定建仓季度的 {s['entries']} 次持有，在公司融资公告或招股书里找到点名该基金原文的 {s['entriesQuoted']} 次，其中明确写'领投'的 {s['led']} 次。",
             "- 只申报 13F 的基金不写理由，这部分没有原文可引。", "", "## 我们首选公司上的基金：公司原文", ""]
    for x in p["financing"]:
        rel = "、".join(REL_ZH[r] for r in x.get("relation", [])) or "公司文件里没有点名"
        lines.append(f"### {x['ticker']} · {x['fund']}（建仓 {x['entryPeriod']}；关系：{rel}）")
        lines += ([f"- [{q['form']} {q['filed']}]({q['url']})：{q['quote']}" for q in x["quotes"]] or ["- 建仓季度内公司的融资公告和招股书没有点名这家基金。"])
        lines.append("")
    lines += ["## 13D 第 4 项（交易目的）", "", "| 公司 | 申报人 | 日期 | 类别 | 原文（节选） |", "|---|---|---|---|---|"]
    for x in p["thirteenD"]:
        q = (x["purpose"] or "（本次修订没有重写第 4 项）").replace("|", "/")[:300]
        lines.append(f"| {x['ticker']} | {x['filer'][:40]} | [{x['filed']}]({x['url']}) | {'、'.join(LABEL_ZH[l] for l in x['labels']) or '—'} | {q} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
