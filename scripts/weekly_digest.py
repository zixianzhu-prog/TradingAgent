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
GUIDE = {"raised": "raised full-year guidance", "lowered": "lowered guidance", "narrowed": "narrowed guidance",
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


def guidance_note() -> str | None:
    rows = [r for r in load("state/guidance-backtest/results.json", {}).get("rows", []) if r.get("drop") and "252" in r]
    if len(rows) < 30:
        return None
    med = statistics.median(r["252"] for r in rows)
    beat = sum(r["252"] > 0 for r in rows) / len(rows)
    return (f"Backtest note: when a health-care company raised guidance and still fell 15%+ vs XBI within a month "
            f"({len(rows)} cases, 2021-2025), it trailed XBI by a median {abs(med):.0%} over the next year; {beat:.0%} beat XBI. "
            "So those names stay at a starter position, not a buy-the-dip add.")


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
        ("Paper tickets today", ticket_lines() + ([guidance_note()] if guidance_note() else [])),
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
