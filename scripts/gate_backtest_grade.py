"""Grade the Serenity gates on historical filings for the gate backtest (state/gate-backtest/<date>.json).

For each company in a snapshot (Codex T10, scripts/gate_backtest.py) this uses only the 10-K and 10-Q filed on or before
the date, and the same code paths as the live review:
  1. AI check (candidate_filter): AI sentences from the 10-K (10-Q fallback), the model labels them, the quote is verified.
     Only AI-medicine companies (AI in its own product, core or feature, for a medical decision, research or clinical
     workflow) go on; the core/feature label is kept.
  2. Gates: customer (claude_customer_review), supply chain + earnings (claude_chain_review), chokepoint + multi-node
     (claude_control_review), counter-thesis (claude_counter_review). The model extracts quoted facts; code grades them.
Differences from the live system, so nothing from after the date leaks in:
  * no carry-forward of earlier evidence and no current memo or thesis: the chain thesis is the generic adoption thesis
    built from the historical AI quote;
  * counter-thesis: there is no historical valuation model, so valuation counts as examined and the gate is judged on
    supply, demand, substitution and geopolitics;
  * management/governance is not graded (it needs proxies and 8-K timelines as of the date).
Decision, as serenity_gate_engine: research-ready = supply chain, customer, earnings and counter-thesis all pass; any
fail = reject; else watch. Results are saved per company, so a stopped run resumes where it left off.

    SEC_USER_AGENT="Name email" PYTHONPATH=scripts python3 scripts/gate_backtest_grade.py --as-of 2022-06-30
"""
from __future__ import annotations

import argparse
import os
import sys
from concurrent.futures import ThreadPoolExecutor

import candidate_filter as cf
import claude_chain_review as chain
import claude_cli
import claude_control_review as control
import claude_counter_review as counter
import claude_customer_review as customer
import gate_backtest as gb
import prepare_claude_review as pcr

HARD = ("supply_chain_map", "customer_dependency", "earnings_validation")
NO_VALUATION = {"examined": True, "summary": "历史回测：没有当时的估值模型，估值一项不检验"}


def ai_check(c: dict, model: str) -> dict:
    filings = [(f["form"], f["filed"], f["url"]) for f in c.get("filings", [])]
    order = [f for f in filings if f[0] == "10-K"] + [f for f in filings if f[0] == "10-Q"]
    fetched = False
    for form, filed, url in order:
        text = pcr.filing_text(url, allow_fetch=True) or ""
        fetched = fetched or bool(text)
        picked = cf.ai_sentences(text)
        if not picked:
            continue
        ans = cf.ask(c["ticker"], c["company"], picked, model) or {}
        if not ans.get("verdict"):
            continue   # no usable answer: try the next filing; never recorded as "not AI" (Codex T18)
        if not pcr.locate(text, ans.get("quote") or ""):
            ans = {**ans, "verdict": "unverified", "reason": "quote not found in the filing"}
        return {"filing": url, **ans}
    if not fetched or any(cf.ai_sentences(pcr.filing_text(u, allow_fetch=False) or "") for _, _, u in order):
        return {}   # filings unreadable, or AI text without a usable answer: retry on the next run
    return {"verdict": "none", "use": "none", "quote": None, "reason": "no AI sentence in the 10-K or 10-Q"}


def is_ai_medicine(ai: dict) -> bool:
    # AI in the company's own product (core or a real feature) used for a medical decision, research or clinical workflow.
    # The live filter admits a feature only with an FDA-cleared AI device; that list is not rebuilt for history, and the
    # model's core/feature label for the same company flips from year to year (RLAY's Dynamo: core in 2022, feature in
    # 2023), so the backtest keeps both and records the label.
    return ai.get("verdict") in ("core", "feature") and ai.get("use") in ("medical_decision", "research_development", "clinical_workflow")


def decision(gates: dict) -> str:
    states = {g: (gates.get(g) or {}).get("status") for g in (*HARD, "counter_thesis", "chokepoint_evidence", "multi_node_control")}
    if any(s == "fail" for s in states.values()):
        return "reject"
    if all(states[g] == "pass" for g in (*HARD, "counter_thesis")):
        return "research-ready"
    return "watch"


def grade(c: dict, model: str) -> dict:
    t = c["ticker"]
    filings = [(f["form"], f["filed"], f["url"]) for f in c.get("filings", [])]
    known = (c.get("gates") or {}).get("ai")
    ai = known if known and known.get("verdict") else ai_check(c, model)   # an earlier run's AI check is reused
    out = {"ai": {k: ai.get(k) for k in ("verdict", "use", "quote", "reason", "filing")}}
    if not ai.get("verdict"):
        out["decision"] = "incomplete"   # the AI check did not finish; a rerun retries it
        return out
    if not is_ai_medicine(ai):
        out["decision"] = "not-ai-medicine"
        return out
    gates = {}
    p = customer.gate_passages(filings)
    a = customer.ask(t, p, model)
    if a:
        gates["customer_dependency"] = customer.to_gate(a, p)[0]
    thesis = (f'Adoption of the company\'s AI product, which its filing describes as "{ai.get("quote")}", grows its revenue, '
              "customers or partnerships.")
    p = chain.gate_passages(filings)
    a = chain.ask(t, thesis, p, model)
    if a:
        gates["supply_chain_map"], gates["earnings_validation"], _ = chain.to_gates(a, p)
    p = control.gate_passages(filings)
    a = control.ask(t, p, model)
    if a:
        gates["chokepoint_evidence"], gates["multi_node_control"], _ = control.to_gates(a, p)
    p = counter.gate_passages(filings, [])
    a = counter.ask(t, p, model)
    if a:
        gates["counter_thesis"] = counter.to_gate(a, p, NO_VALUATION)[0]
    out["gates"] = {g: {"status": v.get("status"), "reason": (v.get("reason") or "")[:400]} for g, v in gates.items()}
    complete = len(gates) == 6
    out["decision"] = decision(gates) if complete else "incomplete"
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--as-of", choices=gb.ALL_DATES, action="append")
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--parallel", type=int, default=3)
    args = parser.parse_args()
    if "@" not in os.getenv("SEC_USER_AGENT", ""):
        sys.exit("Set SEC_USER_AGENT with your contact email (SEC fair-access policy).")
    for day in args.as_of or gb.DATES:
        snap = gb.load_snapshot(day)
        todo = [c for c in snap["companies"] if (c.get("gates") or {}).get("decision") in (None, "incomplete")
                or ((c.get("gates") or {}).get("decision") == "not-ai-medicine" and is_ai_medicine((c.get("gates") or {}).get("ai") or {}))]
        print(f"{day}: {len(todo)} of {len(snap['companies'])} to grade")

        def one(c):
            try:
                return c["ticker"], grade(c, args.model), ""
            except claude_cli.ClaudeCLIError as exc:   # quota or timeout: leave it ungraded, a rerun resumes
                return c["ticker"], None, str(exc)[:120]

        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            for t, result, note in pool.map(one, todo):
                if result is None:
                    print(f"  {t}: not graded ({note})")
                    continue
                gb.save_gates(day, t, {**result, "backend": os.environ.get("EXTRACT_BACKEND", "claude")})   # this thread only
                states = " ".join(f"{g.split('_')[0]}={v['status']}" for g, v in (result.get("gates") or {}).items())
                print(f"  {t}: {result['decision']} {states}")


if __name__ == "__main__":
    main()
