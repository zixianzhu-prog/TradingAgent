"""Weekly plain-text digest for Peter: what changed in the last 7 days, today's paper tickets, the next two weeks of
events, new private-company leads, and what needs a decision. English, plain text, ready to paste into an email
(the system never sends email). Rebuilt every run from today's files; no model.

    python3 scripts/weekly_digest.py      -> outputs/weekly-digest.txt
"""
from __future__ import annotations

import json
import statistics
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs/weekly-digest.txt"
ACTION = {"buy": "paper buy", "starter": "paper starter", "wait": "wait", "avoid": "avoid"}
KIND = {"财报": "earnings (estimated)", "临床试验主要完成": "trial primary completion (estimated)", "FDA 审批截止日": "FDA action date",
        "FDA 顾问委员会": "FDA advisory committee", "数据读出": "data readout", "大会报告": "conference presentation", "投资者活动": "investor event"}
GUIDE = {"raised": "raised full-year guidance", "lowered": "lowered guidance", "withdrawn": "withdrew guidance", "narrowed": "narrowed guidance",
         "upper end": "expects the upper end of guidance", "reaffirmed": "reaffirmed guidance"}


def load(name: str, default):
    try:
        return json.loads((ROOT / name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def snapshot(day: str) -> dict:
    return load(f"state/daily-snapshots/{day}.json", {})


def week_changes(today: date) -> list[str]:
    days = sorted(p.stem for p in (ROOT / "state/daily-snapshots").glob("*.json"))
    now = [d for d in days if d <= today.isoformat()]
    old = [d for d in days if d <= (today - timedelta(days=7)).isoformat()]
    if not now or not old:
        return ["No snapshot from a week ago to compare with."]
    a, b = snapshot(old[-1]), snapshot(now[-1])
    lines = []
    entered = sorted(set(b.get("researchReady", [])) - set(a.get("researchReady", [])))
    left = sorted(set(a.get("researchReady", [])) - set(b.get("researchReady", [])))
    if entered:
        lines.append("Became research-ready: " + ", ".join(entered))
    if left:
        lines.append("No longer research-ready: " + ", ".join(left))
    ta, tb = a.get("tickets", {}), b.get("tickets", {})
    for t in sorted(set(ta) | set(tb)):
        x, y = ta.get(t, {}), tb.get(t, {})
        if not x and y:
            lines.append(f"{t}: new ticket, {ACTION.get(y.get('action'), y.get('action'))}")
        elif x and not y:
            lines.append(f"{t}: no longer on the ticket list")
        elif x.get("action") != y.get("action"):
            lines.append(f"{t}: {ACTION.get(x.get('action'))} -> {ACTION.get(y.get('action'))}")
        elif x.get("limit") and y.get("limit") and abs(y["limit"] / x["limit"] - 1) > 0.05:
            lines.append(f"{t}: limit ${x['limit']:.2f} -> ${y['limit']:.2f}")
    return lines or [f"No change in research-ready names or ticket actions since {old[-1]}."]


def ticket_lines() -> list[str]:
    lines = []
    for t in load("state/order-tickets.json", {}).get("tickets", []):
        if t["action"] not in ("buy", "starter"):
            continue
        line = f"{t['ticker']}: {ACTION[t['action']]} {t['positionPct']:.1%}, price ${t['price']:.2f}, limit ${t['limitPrice']:.2f}"
        ctx = t.get("belowFloorContext") or {}
        if ctx:
            m = (ctx.get("market") or {}).get("20") or {}
            line += f"; below the safety floor ${t['safetyFloor']:.2f}"
            if m:
                line += f" (20-day {m['stockReturn']:+.0%} vs XBI {m['xbiReturn']:+.0%})"
            g = ctx.get("guidance")
            if g:
                line += f"; last report {GUIDE.get(g['direction'], g['direction'])}"
        lines.append(line)
    return lines or ["No buy or starter tickets today."]


def bucket_median(rows: list[dict], lo: float, hi: float) -> float | None:
    vals = [r["252"] for r in rows if lo < r["move20"] <= hi and "252" in r]
    return statistics.median(vals) if len(vals) >= 30 else None


def guidance_note() -> str | None:
    rows = [r for r in load("state/guidance-backtest/results.json", {}).get("rows", []) if "252" in r]
    drop = [r for r in rows if r.get("drop")]
    if len(drop) < 30:
        return None
    base = statistics.median(r["252"] for r in rows)
    med = statistics.median(r["252"] for r in drop)
    beat = sum(r["252"] > 0 for r in drop) / len(drop)
    worse = med < base - 0.03
    note = (f"Backtest note: when a health-care company raised guidance and still fell 15%+ vs XBI within a month "
            f"({len(drop)} cases, 2021-2025), it trailed XBI by a median {abs(med):.0%} over the next year "
            f"(all raises: {abs(base):.0%}); {beat:.0%} beat XBI. "
            + ("Worse than the base, so those names stay at a starter position, not a buy-the-dip add."
               if worse else "No better than the base, so the drop is not evidence of a bargain; those names stay at a starter position."))
    up = bucket_median(rows, 0.15, 9)
    if up is not None:
        t = next((x for x in load("state/backtest-ledger.json", {}).get("tests", []) if x["name"].startswith("上调指引后 20 日大涨")), None)
        verdict = ("it survives the multiple-testing correction, though only at the margin" if t and t.get("survives")
                   else "nominally significant only, not after correcting for all the hypotheses we tested")
        note += f" Names that rose 15%+ after raising trailed by a median {abs(up):.0%}, worse than the base ({verdict}), so this is a warning, not a rule."
    cut = load("state/guidance-cut-backtest/results.json", {}).get("verdict") or {}
    if cut.get("supported") is not None:
        note += (f" Guidance cuts ({cut['n']} cases): after the next day's close they trailed XBI by a median {abs(cut['median']):.0%} over a year"
                 + (", worse than raises, so a cut stays an exit trigger." if cut["supported"] else
                    ", not clearly worse than raises; most of the damage is on the release day, so the exit trigger is kept but not sold as loss avoidance."))
    return note


def chase_lines() -> list[str]:
    out = []
    for t in load("state/order-tickets.json", {}).get("tickets", []):
        c = t.get("chaseWarning")
        if c:
            out.append(f"{t['ticker']} ({ACTION.get(t['action'], t['action'])}): raised guidance on {c['guidance']['date']}, "
                       f"then {c['move20']:+.0%} vs XBI in 20 trading days. Warning only: do not chase.")
    return out


def filing_lines(today: date) -> list[str]:
    since = (today - timedelta(days=7)).isoformat()
    rows = [a for a in load("state/filing-alerts.json", {}).get("alerts", []) if a["date"] >= since and a["level"] != "低"]
    level = {"高": "important", "看": "to read"}
    return [f"{a['date']} {a['ticker']} {a['form']} ({level[a['level']]}): {a['url']}" for a in sorted(rows, key=lambda a: (a["level"] != "高", a["date"]))][:8] \
        or ["No important new SEC filings for held or ticketed names this week."]


def mgmt_lines() -> list[str]:
    events = load("state/management-changes.json", {}).get("events", [])
    kind = {"leave": "leaving", "join": "joining", "unknown": "officer change"}
    rows = [e for e in events if e["level"] in ("高", "中") and e["kind"] != "unknown"]
    return [f"{e['date']} {e['ticker']} ({kind[e['kind']]}, {'important' if e['level'] == '高' else 'note'}): {e['quote'][:140]}" for e in rows][:6] \
        or ["No CEO, CFO or other key officer changes in the last 60 days for ticketed or deep-review names."]


def recall_lines() -> list[str]:
    rows = [(t, r) for t, rs in load("state/fda-recalls.json", {}).get("companies", {}).items() for r in rs if r.get("level") == "高"]
    return [f"{r['date']} {t} Class I recall: {r['product'][:90]} ({r['reason'][:80]})" for t, r in sorted(rows, key=lambda x: x[1]["date"], reverse=True)][:5] \
        or ["No Class I FDA recalls in the last year for ticketed or deep-review names."]


def research_lines() -> list[str]:
    out = []
    led = load("state/backtest-ledger.json", {}).get("tests", [])
    if led:
        nominal = [t for t in led if t.get("p") is not None and t["p"] < 0.05]
        kept = [t for t in led if t.get("survives")]
        out.append(f"Backtest ledger: {len(led)} hypotheses tested; {len(nominal)} nominally significant, {len(kept)} survive a "
                   "Benjamini-Hochberg correction at 10% FDR. Our rules are conservative 'do not buy on this event' rules, "
                   "not proven buy signals.")
    mit = [r for r in load("state/mit-pos-sensitivity.json", {}).get("rows", []) if r.get("ratio") is not None]
    if mit:
        out.append(f"Approval odds by therapeutic area (MIT Project ALPHA, Wong-Siah-Lo 2019) instead of BIO's average would lower "
                   f"{sum(r['ratio'] < 0.8 for r in mit)} drug valuations (mostly oncology) and raise {sum(r['ratio'] > 1.25 for r in mit)}; "
                   "reference only until you confirm this is the MIT paper you meant.")
    mc = load("state/rnpv-monte-carlo.json", {}).get("rows", [])
    if mc:
        likely = [r["ticker"] for r in mc if (r.get("probAbovePrice") or 0) >= 0.6]
        out.append(f"Monte Carlo around the drug rNPV ({len(mc)} names): value above price in 60%+ of draws for {', '.join(likely) or 'none'}; "
                   "peak-sales cases are mostly unverified, so treat this as a screen, not a call.")
    return out or ["No research notes this week."]


def event_lines(today: date, days: int = 14) -> list[str]:
    end = (today + timedelta(days=days)).isoformat()
    out = []
    for e in load("state/event-calendar.json", {}).get("events", []):
        if today.isoformat() <= e["date"] <= end:
            what = KIND.get(e["kind"], e["kind"]) + (f": {e['quote'][:90]}" if e.get("quote") else "")
            out.append(f"{e['date']} {e['ticker']} - {what}")
    return out or [f"No dated events in the next {days} days."]


def newco_lines(limit: int = 5) -> list[str]:
    out = []
    for c in load("state/new-company-funding.json", {}).get("companies", []):
        people = [m for m in c.get("matches", []) if m.get("type") == "tracked_person"]
        strong = [m for m in c.get("matches", []) if m.get("type") == "scientist" and m.get("strong")]
        if not (people or strong or c.get("ipo")):
            continue
        bits = [f"{m['person']} ({m['ticker']})" for m in people] + [f"{m['person']} (OpenAlex, institution match)" for m in strong]
        line = f"{c['company']}: ${(c.get('sold') or 0) / 1e6:,.1f}M sold"
        if bits:
            line += "; board/officers include " + ", ".join(bits)
        if c.get("ipo"):
            line += f"; filed {c['ipo']['form']} on {c['ipo']['date']}"
        out.append(line)
    return out[:limit] or ["No new private-company leads this week."]


def build(today: date | None = None) -> str:
    today = today or date.today()
    pp = load("state/paper-portfolio.json", {})
    agent, xbi = pp.get("agent") or {}, pp.get("xbi") or {}
    perf = f"Paper portfolio: {agent.get('sessions', 0)} of {pp.get('minimumSessions', 60)} trading days"
    if agent.get("cumulativeReturn") is not None and xbi.get("cumulativeReturn") is not None:
        perf += f", {agent['cumulativeReturn']:+.2%} vs XBI {xbi['cumulativeReturn']:+.2%}"
    sections = [
        (f"Weekly research update - {today.isoformat()}", [perf + ". Paper only; every ticket needs human approval; no broker connection."]),
        ("What changed this week", week_changes(today)),
        ("Paper tickets today", ticket_lines() + chase_lines() + ([guidance_note()] if guidance_note() else [])),
        ("Management changes (last 60 days)", mgmt_lines()),
        ("FDA Class I recalls (last year)", recall_lines()),
        ("New SEC filings (held or ticketed names)", filing_lines(today)),
        ("Research notes", research_lines()),
        ("Next two weeks", event_lines(today)),
        ("New private companies (Form D)", newco_lines()),
        ("Needs your input", ["Which MIT paper you had in mind (we use three MIT sources for now).",
                              "Whether specialist-fund holdings (13D/13G/13F) are an acceptable benchmark in place of public commentary."]),
    ]
    lines = []
    for title, items in sections:
        lines += [title, ""] + ([items[0]] if title.startswith("Weekly") else [f"- {x}" for x in items]) + [""]
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    OUT.write_text(build(), encoding="utf-8")
    print(str(OUT))


if __name__ == "__main__":
    main()
