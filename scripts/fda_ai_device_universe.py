"""Public companies behind FDA's list of AI-enabled medical devices that our universe does not cover yet.

Peter's gap for companies under $1B: the screen started at a $300M market cap and the FDA AI device list was only
used to check names already in the pool. This reads it the other way round: every device sponsor
(state/fda-ai-devices.json, 1,600+ FDA authorizations) is matched by normalized name to the SEC ticker list; listed
sponsors not in state/candidate-filter.json are new candidates, with market cap (yfinance) to flag those under $1B.
A device authorization proves a product cleared FDA, not revenue or an edge: a new name still goes through the
Serenity review and the hard filter. Name matching misses subsidiaries filed under a different name.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python scripts/fda_ai_device_universe.py   -> state/fda-ai-device-universe.json, outputs/fda-ai-device-universe.md
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/fda-ai-device-universe.json"
REPORT = ROOT / "outputs/fda-ai-device-universe.md"
SUFFIX = re.compile(r"\b(?:inc|incorporated|corp|corporation|co|company|ltd|limited|llc|lp|plc|gmbh|ag|sa|s\.a|nv|n\.v|bv|b\.v|"
                    r"pte|pty|oy|ab|as|kk|k\.k|spa|srl|holdings?|group|the)\b\.?", re.I)


def norm(name: str) -> str:
    name = re.sub(r"\(.*?\)", " ", (name or "").lower()).replace("&", " and ")
    return re.sub(r"[^a-z0-9]+", " ", SUFFIX.sub(" ", name)).strip()


def sponsors(devices: list[dict]) -> dict[str, dict]:
    out = defaultdict(lambda: {"names": set(), "devices": 0, "latest": "", "panels": set(), "recent": []})
    for d in devices:
        key = norm(d.get("manufacturer"))
        if not key:
            continue
        s = out[key]
        s["names"].add(d["manufacturer"])
        s["devices"] += 1
        day = d.get("decisionDate") or ""
        iso = f"{day[6:10]}-{day[0:2]}-{day[3:5]}" if re.fullmatch(r"\d\d/\d\d/\d{4}", day) else day
        s["latest"] = max(s["latest"], iso)
        if d.get("panel"):
            s["panels"].add(d["panel"])
        s["recent"].append((iso, d.get("device"), d.get("submissionNumber"), d.get("fdaUrl")))
    return out


GENERIC = {"medical", "health", "healthcare", "systems", "system", "technologies", "technology", "imaging", "general", "international",
           "global", "american", "united", "national", "digital", "advanced", "applied", "life", "sciences", "science", "bio", "biomedical",
           "smart", "first", "new", "data", "vision", "care", "device", "devices", "diagnostics", "surgical", "solutions", "software",
           "innovations", "labs", "research", "clinical", "precision", "image", "intelligent", "neuro", "cardio", "philips", "siemens"}


def first_word(key: str) -> str | None:
    w = key.split()[0] if key else ""
    return w if len(w) >= 5 and w not in GENERIC and not w.isdigit() else None


LOOSE = {"holdings", "laboratories", "technologies", "technology", "medical", "systems", "health", "healthcare", "network",
         "spine", "daltonics", "ai", "instruments", "international", "lifesciences", "lifeciences", "us"}   # words a parent and its unit share


def second_words_clash(a: str, b: str) -> bool:
    """'sight diagnostics' vs 'sight sciences', 'healthy io' vs 'healthy extracts': distinct second words, different firms."""
    wa, wb = a.split()[1:2], b.split()[1:2]
    return bool(wa and wb and wa[0] != wb[0] and wa[0] not in LOOSE and wb[0] not in LOOSE)


def match(spons: dict, sec: dict) -> list[dict]:
    titles, firsts = defaultdict(list), defaultdict(list)
    for v in sec.values():
        if v.get("ticker"):
            k = norm(v.get("title"))
            titles[k].append(v)
            if first_word(k):
                firsts[first_word(k)].append(v)
    rows = []
    for key, s in spons.items():
        hits, how = titles.get(key), "全名"
        if not hits and first_word(key) and len({norm(v["title"]) for v in firsts.get(first_word(key), [])}) == 1:
            cand = firsts[first_word(key)]
            if not second_words_clash(key, norm(cand[0]["title"])):
                hits, how = cand, "近似（首词），需人工确认"      # one listed company only: no ambiguity
        if not hits:
            continue
        v = sorted(hits, key=lambda x: len(x["ticker"]))[0]     # the common share, not warrants or units
        recent = sorted(s["recent"], reverse=True)[:3]
        rows.append({"ticker": v["ticker"].upper(), "secName": v["title"], "match": how, "cik": int(v["cik_str"]), "fdaNames": sorted(s["names"]), "devices": s["devices"],
                     "latest": s["latest"], "panels": sorted(s["panels"]),
                     "recent": [{"date": a, "device": b, "number": c, "url": u} for a, b, c, u in recent]})
    merged = {}
    for r in rows:      # several FDA sponsor spellings can land on one ticker
        m = merged.setdefault(r["ticker"], r)
        if m is not r:
            m["devices"] += r["devices"]
            m["fdaNames"] = sorted(set(m["fdaNames"]) | set(r["fdaNames"]))
            m["latest"] = max(m["latest"], r["latest"])
            m["panels"] = sorted(set(m["panels"]) | set(r["panels"]))
            m["recent"] = sorted(m["recent"] + r["recent"], key=lambda x: x["date"], reverse=True)[:3]
            if r["match"] == "全名":
                m["match"] = "全名"
    return sorted(merged.values(), key=lambda r: (-r["devices"], r["ticker"]))


def health_check(rows: list[dict], sec: dict, agent: str | None, fetch=None) -> None:
    """Keep a first-word match only when SEC lists the listed company under a health-care SIC code (Zebra Medical
    Vision is not Zebra Technologies). Needs SEC_USER_AGENT; without it, approximate matches are dropped."""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from guidance_drop_backtest import health_sic
    if fetch is None:
        import beneficiary_mapper as mapper
        fetch = mapper.http_json
    ciks = {v["ticker"].upper(): int(v["cik_str"]) for v in sec.values() if v.get("ticker")}
    for r in rows:
        if r["match"] == "全名":
            continue
        sic = None
        if agent and r["ticker"] in ciks:
            try:
                d = fetch(f"https://data.sec.gov/submissions/CIK{ciks[r['ticker']]:010d}.json", agent)
                sic = d.get("sic")
                r["sicDescription"] = d.get("sicDescription")
            except Exception:
                sic = None
        r["drop"] = not health_sic([sic])


def market_caps(tickers: list[str]) -> dict[str, float | None]:
    out = {}
    try:
        import yfinance as yf
    except ImportError:
        return {t: None for t in tickers}
    for t in tickers:
        try:
            cap = yf.Ticker(t).fast_info.get("marketCap")
            out[t] = float(cap) if cap else None
        except Exception:
            out[t] = None
    return out


def render(rows: list[dict], generated: str, total: int) -> str:
    new = [r for r in rows if not r["inUniverse"]]
    small = [r for r in new if r.get("marketCap") and r["marketCap"] < 1e9]
    lines = ["# FDA AI 器械清单里的上市公司：候选池之外的新名字", "",
             f"生成：{generated}。FDA AI 器械清单 {total} 个授权，按申请公司名称和 SEC 上市公司代码表对接，匹配到 {len(rows)} 家上市公司；"
             f"其中 {len(new)} 家不在我们的候选池里，{len(small)} 家市值在 10 亿美元以下。"
             "FDA 授权只证明产品获批，不证明收入或竞争壁垒；新名字仍要过 Serenity 审查和硬过滤。名称匹配会漏掉以子公司名义申请的情况。", "",
             "| 股票 | 公司 | FDA 上的申请名 | 匹配 | 器械数 | 最近授权 | 市值 | 在候选池 | 最近的器械 |", "|---|---|---|---|---:|---|---:|---|---|"]
    for r in sorted(rows, key=lambda r: (r["inUniverse"], -(r["devices"]))):
        cap = f"${r['marketCap'] / 1e9:,.2f}B" if r.get("marketCap") else "—"
        rec = r["recent"][0] if r["recent"] else {}
        lines.append(f"| {r['ticker']} | {r['secName']} | {'；'.join(r['fdaNames'][:2])} | {r['match']} | {r['devices']} | {r['latest']} | {cap} | "
                     f"{'是' if r['inUniverse'] else '**否**'} | [{(rec.get('device') or '')[:50]}]({rec.get('url') or ''}) |")
    return "\n".join(lines) + "\n"


def main() -> None:
    devices = json.loads((ROOT / "state/fda-ai-devices.json").read_text(encoding="utf-8")).get("devices", [])
    sec = json.loads((ROOT / "state/sec-company-tickers.json").read_text(encoding="utf-8"))
    flt = json.loads((ROOT / "state/candidate-filter.json").read_text(encoding="utf-8"))
    universe = set((flt.get("companies") or {}).keys())
    rows = match(sponsors(devices), sec)
    import os
    health_check(rows, sec, os.environ.get("SEC_USER_AGENT"))
    rows = [r for r in rows if not r.pop("drop", False)]
    caps = market_caps([r["ticker"] for r in rows])
    for r in rows:
        r["marketCap"] = caps.get(r["ticker"])
        r["inUniverse"] = r["ticker"] in universe
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.write_text(json.dumps({"generatedAt": generated, "devices": len(devices), "companies": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(rows, generated, len(devices)), encoding="utf-8")
    new = [r for r in rows if not r["inUniverse"]]
    print(json.dumps({"listed": len(rows), "new": len(new), "newUnder1B": [r["ticker"] for r in new if r.get("marketCap") and r["marketCap"] < 1e9]}))


if __name__ == "__main__":
    main()
