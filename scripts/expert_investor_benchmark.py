"""Build an auditable expert-investor benchmark beside the Serenity agent.

The benchmark has two deliberately separate questions:

1. Did an expert and the agent independently select the same company?
2. Did either source subsequently outperform XBI with acceptable drawdown?

Overlap is corroboration, never proof of skill.  An expert is called a qualified
benchmark only after at least ``MIN_MATURE`` ticker-level observations mature at
the primary 120-session horizon, with positive direction-adjusted excess return
and a hit rate of at least 50%.  The threshold is fixed before results are read.
Fund filings and public commentary remain separate evidence classes.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from math import comb, sqrt
from pathlib import Path
from statistics import mean, stdev


ROOT = Path(__file__).resolve().parents[1]
OPINIONS = ROOT / "state/opinion-benchmark.json"
FUND_COMPARISON = ROOT / "state/fund-vs-serenity.json"
TICKETS = ROOT / "state/order-tickets.json"
LEADERS = ROOT / "trend-agent/opinion-leaders.json"
FUND_HISTORY = ROOT / "state/fund-stake-study.json"
BLIND_LEDGER = ROOT / "outputs/blind-test-ledger.jsonl"
BLIND_RESULTS = ROOT / "state/blind-test.json"
MATCHED_CONTROL_LEDGER = ROOT / "outputs/agent-matched-control-ledger.jsonl"
STATE = ROOT / "state/expert-investor-benchmark.json"
REPORT = ROOT / "outputs/expert-investor-benchmark.md"
HORIZONS = (20, 60, 120)
PRIMARY_HORIZON = 120
MIN_MATURE = 20
POSITIVE_ACTIONS = {"buy", "starter"}
COMPOSITE_NAME = "Pre-registered top-fund composite"


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def load_jsonl(path: Path) -> list[dict]:
    try:
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    except (OSError, json.JSONDecodeError):
        return []


def metrics(rows: list[dict]) -> dict:
    def signed(row):
        value = row.get("signedExcessXbi")
        return row.get("signedExcess") if value is None else value

    def hit(row):
        value = row.get("directionHit")
        return row.get("directionCorrect") if value is None else value

    hits = [bool(hit(row)) for row in rows]
    signed_values = [float(signed(row)) for row in rows]
    hit_rate = mean(hits) if hits else None
    # Wilson is more honest than a naked hit rate for the very small samples
    # in the current forward-only ledger.  Use a 90% interval so it remains
    # interpretable beside the project's other 90% uncertainty bands.
    if hits:
        z, n = 1.6448536269514722, len(hits)
        center = (hit_rate + z * z / (2 * n)) / (1 + z * z / n)
        radius = z * sqrt((hit_rate * (1 - hit_rate) + z * z / (4 * n)) / n) / (1 + z * z / n)
        hit_interval = [max(0.0, center - radius), min(1.0, center + radius)]
    else:
        hit_interval = None
    # A return interval is not useful with one or two observations.  Only
    # expose the approximate interval after five independent thesis episodes.
    signed_interval = None
    if len(signed_values) >= 5:
        margin = 1.6448536269514722 * stdev(signed_values) / sqrt(len(signed_values))
        signed_interval = [mean(signed_values) - margin, mean(signed_values) + margin]
    return {
        "samples": len(rows),
        "distinctTickers": len({str(row.get("ticker") or "") for row in rows}),
        "hitRate": hit_rate,
        "hitRateInterval90": hit_interval,
        "meanSignedExcessXbi": mean(signed_values) if signed_values else None,
        "meanSignedExcessInterval90": signed_interval,
        "meanMaxDrawdown": mean(float(row["maxDrawdown"]) for row in rows if row.get("maxDrawdown") is not None)
        if any(row.get("maxDrawdown") is not None for row in rows) else None,
    }


def independent_fund_episodes(comparison: dict) -> tuple[list[dict], int]:
    """Collapse repeated disclosures of the same continuing fund thesis.

    A 13G followed by a quarterly 13F increase is not two independent ideas.
    Consecutive same-direction disclosures for one fund/ticker therefore form
    one episode.  A later direction reversal starts a new episode.  This is
    intentionally stricter than counting every SEC form as a sample.
    """
    grouped: dict[tuple[str, str], list[dict]] = {}
    raw = 0
    for row in comparison.get("observations", []):
        if not row.get("fund") or not row.get("ticker") or row.get("direction") == "neutral":
            continue
        raw += 1
        grouped.setdefault((str(row["fund"]), str(row["ticker"])), []).append(row)
    episodes = []
    for rows in grouped.values():
        previous_direction = None
        for row in sorted(rows, key=lambda item: (str(item.get("visibleDate") or ""), str(item.get("source") or ""))):
            if row.get("direction") == previous_direction:
                continue
            episodes.append(row)
            previous_direction = row.get("direction")
    return sorted(episodes, key=lambda row: (str(row.get("visibleDate") or ""), str(row.get("fund") or ""),
                                              str(row.get("ticker") or ""))), raw


def qualification(primary: dict) -> str:
    if primary["samples"] < MIN_MATURE:
        return "insufficient-sample"
    if (primary.get("meanSignedExcessXbi") or 0) > 0 and (primary.get("hitRate") or 0) >= 0.5:
        return "qualified"
    return "measured-not-qualified"


def fund_records(comparison: dict) -> list[dict]:
    grouped: dict[str, dict[int, list[dict]]] = {}
    directional: dict[str, int] = {}
    episodes, _ = independent_fund_episodes(comparison)
    raw_directional: dict[str, int] = {}
    for observation in comparison.get("observations", []):
        fund = observation.get("fund")
        if fund and observation.get("direction") != "neutral":
            raw_directional[fund] = raw_directional.get(fund, 0) + 1
    for observation in episodes:
        fund = observation.get("fund")
        directional[fund] = directional.get(fund, 0) + 1
        bucket = grouped.setdefault(fund, {h: [] for h in HORIZONS})
        for horizon in HORIZONS:
            result = (observation.get("horizons", {}).get(str(horizon)) or {}).get("fund")
            if result:
                bucket[horizon].append(result)
    out = []
    for name, buckets in sorted(grouped.items()):
        by_horizon = {str(h): metrics(buckets[h]) for h in HORIZONS}
        out.append({"id": name, "name": name, "type": "specialist-fund",
                    "status": qualification(by_horizon[str(PRIMARY_HORIZON)]),
                    "pipeline": {"rawDirectionalDisclosures": raw_directional.get(name, 0),
                                 "directionalSignals": directional.get(name, 0),
                                 "collapsedDuplicates": raw_directional.get(name, 0) - directional.get(name, 0),
                                 "mature120": by_horizon[str(PRIMARY_HORIZON)]["samples"],
                                 "waiting120": max(0, directional.get(name, 0) - by_horizon[str(PRIMARY_HORIZON)]["samples"])},
                    "horizons": by_horizon})
    return out


def priority_fund_names(leaders: dict) -> set[str]:
    """The composite membership is fixed by the curated top-fund configuration.

    Keeping this list outside the observed returns prevents a good recent fund
    from being promoted into the benchmark after its performance is known.
    """
    return {canonical_fund(str(row.get("name") or ""), leaders)
            for row in leaders.get("capitalBehavior", []) if row.get("name")}


def priority_fund_composite(comparison: dict, leaders: dict) -> dict:
    """Pool the pre-registered top funds without pretending disclosures are independent.

    Multiple top funds can disclose the same ticker and direction.  That is one
    company thesis episode, not several return observations.  We therefore keep
    the earliest visible disclosure as the frozen event and expose how many
    distinct funds independently converged on it.
    """
    priority = priority_fund_names(leaders)
    episodes, _ = independent_fund_episodes(comparison)
    grouped: dict[tuple[str, str], list[dict]] = {}
    raw_priority = []
    for row in episodes:
        fund = canonical_fund(str(row.get("fund") or ""), leaders)
        if fund not in priority:
            continue
        normalized = {**row, "fund": fund}
        raw_priority.append(normalized)
        grouped.setdefault((str(row.get("ticker") or ""), str(row.get("direction") or "")), []).append(normalized)

    thesis_episodes = []
    for rows in grouped.values():
        rows.sort(key=lambda row: (str(row.get("visibleDate") or ""), str(row.get("fund") or "")))
        frozen = dict(rows[0])
        frozen["funds"] = sorted({str(row.get("fund") or "") for row in rows})
        frozen["fundCount"] = len(frozen["funds"])
        thesis_episodes.append(frozen)
    thesis_episodes.sort(key=lambda row: (str(row.get("visibleDate") or ""), str(row.get("ticker") or "")))

    by_horizon: dict[str, dict] = {}
    for horizon in HORIZONS:
        outcomes = []
        for row in thesis_episodes:
            result = (row.get("horizons", {}).get(str(horizon)) or {}).get("fund")
            if result:
                outcomes.append({**result, "ticker": row.get("ticker")})
        by_horizon[str(horizon)] = metrics(outcomes)
    primary = by_horizon[str(PRIMARY_HORIZON)]

    source_breakdown = {}
    for source in sorted({str(row.get("source") or "unknown") for row in thesis_episodes}):
        rows = []
        for episode in thesis_episodes:
            if str(episode.get("source") or "unknown") != source:
                continue
            result = (episode.get("horizons", {}).get(str(PRIMARY_HORIZON)) or {}).get("fund")
            if result:
                rows.append({**result, "ticker": episode.get("ticker")})
        source_breakdown[source] = metrics(rows)

    return {
        "name": COMPOSITE_NAME,
        "funds": sorted(priority),
        "status": qualification(primary),
        "method": "earliest visible top-fund disclosure per ticker and direction; duplicate funds do not multiply returns",
        "pipeline": {
            "fundEpisodes": len(raw_priority),
            "independentTickerTheses": len(thesis_episodes),
            "collapsedCrossFundDuplicates": len(raw_priority) - len(thesis_episodes),
            "multiFundConsensus": sum(row.get("fundCount", 0) >= 2 for row in thesis_episodes),
            "mature120": primary["samples"],
            "waiting120": max(0, len(thesis_episodes) - primary["samples"]),
        },
        "horizons": by_horizon,
        "sourceBreakdown120": source_breakdown,
        "episodes": [{"ticker": row.get("ticker"), "direction": row.get("direction"),
                      "visibleDate": row.get("visibleDate"), "funds": row.get("funds"),
                      "fundCount": row.get("fundCount"), "source": row.get("source")}
                     for row in thesis_episodes],
    }


def public_records(opinions: dict, leaders: dict) -> list[dict]:
    grouped: dict[str, dict[int, list[dict]]] = {}
    for row in opinions.get("scores", []):
        horizon = int(row.get("horizon") or 0)
        if horizon not in HORIZONS:
            continue
        grouped.setdefault(row["leaderId"], {h: [] for h in HORIZONS})[horizon].append(row)
    profiles = {row["id"]: row for row in leaders.get("publicOpinion", [])}
    out = []
    for identifier in sorted(set(profiles) | set(grouped)):
        buckets = grouped.get(identifier, {h: [] for h in HORIZONS})
        by_horizon = {str(h): metrics(buckets[h]) for h in HORIZONS}
        profile = profiles.get(identifier, {})
        out.append({"id": identifier, "name": profile.get("name", identifier), "type": "public-opinion",
                    "status": qualification(by_horizon[str(PRIMARY_HORIZON)]),
                    "horizons": by_horizon})
    return out


def canonical_fund(name: str, leaders: dict) -> str:
    low = name.lower()
    for row in leaders.get("capitalBehavior", []):
        aliases = [row.get("name", ""), *row.get("aliases", [])]
        if any(alias and (alias.lower() in low or low in alias.lower()) for alias in aliases):
            return row["name"]
    return name


def historical_fund_records(fund_history: dict, leaders: dict) -> list[dict]:
    """Select provisional benchmark candidates from the survivorship-biased history."""
    out = []
    for name, horizons in fund_history.get("funds", {}).items():
        primary = horizons.get("12m", {})
        samples = int(primary.get("n") or 0)
        if samples < MIN_MATURE:
            status = "insufficient-sample"
        elif (primary.get("mean") or 0) > 0 and (primary.get("beatXbi") or 0) >= 0.5:
            status = "historical-candidate"
        else:
            status = "historical-measured-not-qualified"
        out.append({"id": canonical_fund(name, leaders), "name": canonical_fund(name, leaders),
                    "type": "specialist-fund", "status": status, "samples": samples,
                    "meanExcessXbi": primary.get("mean"), "medianExcessXbi": primary.get("median"),
                    "hitRate": primary.get("beatXbi"), "severeLossRate": primary.get("severeLoss")})
    return sorted(out, key=lambda row: (-row["samples"], row["name"]))


def expert_selections(opinions: dict, leaders: dict | None = None) -> dict[str, list[dict]]:
    """Latest disclosed positive exposure per expert and ticker.

    A current holding is useful for overlap, but it does not enter performance
    until the filing or opinion has a frozen visible date and a mature outcome.
    """
    leaders = leaders or {}
    latest: dict[tuple[str, str, str], dict] = {}
    for row in opinions.get("fund13FSignals", []):
        if row.get("change") == "exited" or not row.get("ticker"):
            continue
        key = ("specialist-fund", canonical_fund(str(row.get("fund")), leaders), str(row["ticker"]).upper())
        candidate = {"expertType": key[0], "expert": key[1], "ticker": key[2],
                     "visibleDate": str(row.get("filed") or "")[:10], "source": "13F",
                     "sourceUrl": row.get("url")}
        if candidate["visibleDate"] >= latest.get(key, {}).get("visibleDate", ""):
            latest[key] = candidate
    for row in opinions.get("fundSignals", []):
        if not row.get("ticker") or not row.get("percent") or float(row["percent"]) <= 0:
            continue
        key = ("specialist-fund", canonical_fund(str(row.get("fund")), leaders), str(row["ticker"]).upper())
        candidate = {"expertType": key[0], "expert": key[1], "ticker": key[2],
                     "visibleDate": str(row.get("filed") or "")[:10], "source": "13D/13G",
                     "sourceUrl": row.get("url")}
        if candidate["visibleDate"] >= latest.get(key, {}).get("visibleDate", ""):
            latest[key] = candidate
    for row in opinions.get("calls", []):
        if row.get("stance") != "positive" or not row.get("ticker"):
            continue
        key = ("public-opinion", str(row.get("leaderId")), str(row["ticker"]).upper())
        candidate = {"expertType": key[0], "expert": key[1], "ticker": key[2],
                     "visibleDate": str(row.get("evaluationStart") or "")[:10], "source": "public-call",
                     "sourceUrl": row.get("sourceUrl")}
        if candidate["visibleDate"] >= latest.get(key, {}).get("visibleDate", ""):
            latest[key] = candidate
    by_ticker: dict[str, list[dict]] = {}
    for row in latest.values():
        by_ticker.setdefault(row["ticker"], []).append(row)
    return {ticker: sorted(rows, key=lambda row: (row["expertType"], row["expert"]))
            for ticker, rows in sorted(by_ticker.items())}


def overlap_summary(selections: dict[str, list[dict]], tickets: dict, records: list[dict],
                    historical: list[dict] | None = None) -> dict:
    rows = tickets.get("tickets", [])
    research_ready = {row["ticker"] for row in rows if row.get("serenityDecision") == "research-ready"}
    actionable = {row["ticker"] for row in rows if row.get("action") in POSITIVE_ACTIONS}
    qualified = {(row["type"], row["id"]) for row in records if row["status"] == "qualified"}
    qualified_tickers = {
        ticker for ticker, sources in selections.items()
        if any((source["expertType"], source["expert"]) in qualified for source in sources)
    }
    historical_candidates = {(row["type"], row["id"]) for row in (historical or [])
                             if row["status"] == "historical-candidate"}
    provisional_tickers = {
        ticker for ticker, sources in selections.items()
        if any((source["expertType"], source["expert"]) in historical_candidates for source in sources)
    }
    return {
        "expertSelectionTickers": sorted(selections),
        "agentResearchReady": sorted(research_ready),
        "agentActionable": sorted(actionable),
        "observedResearchOverlap": sorted(set(selections) & research_ready),
        "observedActionableOverlap": sorted(set(selections) & actionable),
        "qualifiedResearchOverlap": sorted(qualified_tickers & research_ready),
        "qualifiedActionableOverlap": sorted(qualified_tickers & actionable),
        "provisionalResearchOverlap": sorted(provisional_tickers & research_ready),
        "provisionalActionableOverlap": sorted(provisional_tickers & actionable),
        "expertOnlyCoverageGaps": sorted(set(selections) - research_ready),
    }


def top_choice_convergence(selections: dict[str, list[dict]], tickets: dict, records: list[dict],
                           historical: list[dict], leaders: dict) -> dict:
    """Match ranked Serenity choices to independently disclosed specialist funds.

    This is deliberately an overlay, not an input to the stock ranking.  It
    answers Peter's question — whether some of our top choices also appear in
    top specialist portfolios — without using the match to manufacture the
    underlying Serenity result.
    """
    priority = {canonical_fund(row.get("name", ""), leaders)
                for row in leaders.get("capitalBehavior", []) if row.get("name")}
    qualified = {canonical_fund(row["id"], leaders) for row in records
                 if row["type"] == "specialist-fund" and row["status"] == "qualified"}
    historical_candidates = {canonical_fund(row["id"], leaders) for row in historical
                             if row["type"] == "specialist-fund" and row["status"] == "historical-candidate"}
    choices = [row for row in tickets.get("tickets", [])
               if row.get("serenityDecision") == "research-ready" and isinstance(row.get("rank"), int)]
    choices.sort(key=lambda row: (row["rank"], row["ticker"]))
    out = []
    for choice in choices:
        matches = []
        for source in selections.get(choice["ticker"], []):
            if source.get("expertType") != "specialist-fund":
                continue
            fund = canonical_fund(source["expert"], leaders)
            matches.append({**source, "expert": fund, "priorityFund": fund in priority,
                            "qualifiedBenchmark": fund in qualified,
                            "historicalCandidate": fund in historical_candidates})
        matches.sort(key=lambda row: (not row["qualifiedBenchmark"], not row["historicalCandidate"],
                                      not row["priorityFund"], row["expert"]))
        if any(row["qualifiedBenchmark"] for row in matches):
            level = "qualified-benchmark-overlap"
        elif any(row["historicalCandidate"] for row in matches):
            level = "historical-candidate-overlap"
        elif any(row["priorityFund"] for row in matches):
            level = "priority-fund-overlap"
        elif matches:
            level = "specialist-fund-overlap"
        else:
            level = "independent-agent-only"
        potential = choice.get("potential") or {}
        out.append({"rank": choice["rank"], "ticker": choice["ticker"], "company": choice.get("company"),
                    "potential": potential.get("total"), "action": choice.get("action"),
                    "convergenceLevel": level, "fundMatches": matches,
                    "priorityFunds": [row["expert"] for row in matches if row["priorityFund"]],
                    "otherSpecialists": [row["expert"] for row in matches if not row["priorityFund"]]})
    ranked = [row for row in tickets.get("tickets", []) if isinstance(row.get("rank"), int)]
    ready_tickers = {row["ticker"] for row in ranked if row.get("serenityDecision") == "research-ready"}
    control_tickers = {row["ticker"] for row in ranked if row.get("serenityDecision") != "research-ready"}
    priority_tickers = {
        ticker for ticker, sources in selections.items()
        if any(source.get("expertType") == "specialist-fund"
               and canonical_fund(source.get("expert", ""), leaders) in priority for source in sources)
    }
    ready_matches = len(ready_tickers & priority_tickers)
    control_matches = len(control_tickers & priority_tickers)
    population = len(ready_tickers) + len(control_tickers)
    successes = ready_matches + control_matches
    draws = len(ready_tickers)
    enrichment_p = None
    if population and draws and successes:
        denominator = comb(population, draws)
        enrichment_p = sum(comb(successes, i) * comb(population - successes, draws - i) / denominator
                           for i in range(ready_matches, min(successes, draws) + 1)
                           if 0 <= draws - i <= population - successes)
    control = {
        "universe": "all currently ranked candidates",
        "researchReady": len(ready_tickers),
        "researchReadyPriorityMatches": ready_matches,
        "researchReadyRate": ready_matches / len(ready_tickers) if ready_tickers else None,
        "otherRanked": len(control_tickers),
        "otherRankedPriorityMatches": control_matches,
        "otherRankedRate": control_matches / len(control_tickers) if control_tickers else None,
        "oneSidedHypergeometricP": enrichment_p,
        "interpretation": "not-enriched" if enrichment_p is None or enrichment_p >= 0.1 else "enriched-exploratory",
    }
    return {
        "method": "rank first from Serenity evidence and valuation; match specialist funds afterward",
        "priorityFundDefinition": "manually selected specialist funds in opinion-leaders capitalBehavior",
        "choices": out,
        "negativeControl": control,
        "summary": {
            "rankedResearchReady": len(out),
            "withAnySpecialist": sum(bool(row["fundMatches"]) for row in out),
            "withPriorityFund": sum(bool(row["priorityFunds"]) for row in out),
            "withQualifiedBenchmark": sum(row["convergenceLevel"] == "qualified-benchmark-overlap" for row in out),
        },
    }
def historical_comparisons(comparison: dict) -> dict:
    same, conflicts, neutral, retrospective_misses = [], [], [], []
    for row in comparison.get("observations", []):
        if row.get("direction") == "neutral" or row.get("pairingType") != "prior":
            continue
        item = {"ticker": row.get("ticker"), "expert": row.get("fund"), "visibleDate": row.get("visibleDate"),
                "agentDate": row.get("serenityReviewedAt"), "expertDirection": row.get("direction"),
                "agentDecision": row.get("serenityDecision")}
        agent_direction = row.get("serenityDirection")
        if agent_direction == "neutral":
            neutral.append(item)
        elif agent_direction == row.get("direction"):
            same.append(item)
        else:
            conflicts.append(item)
    for row in comparison.get("observations", []):
        outcome = (row.get("horizons", {}).get(str(PRIMARY_HORIZON)) or {}).get("fund")
        if (row.get("direction") == "bullish" and outcome and outcome.get("excessXbi", 0) > 0
                and row.get("serenityDecision") != "research-ready"):
            retrospective_misses.append({"ticker": row.get("ticker"), "expert": row.get("fund"),
                                          "visibleDate": row.get("visibleDate"),
                                          "excessXbi": outcome.get("excessXbi"),
                                          "agentDecision": row.get("serenityDecision")})
    return {"sameDirection": same, "directionConflicts": conflicts, "agentNeutral": neutral,
            "retrospectiveCoverageMisses": retrospective_misses}


def agent_origin_cohorts(comparison: dict, blind_ledger: list[dict], leaders: dict,
                         blind_results: dict | None = None) -> dict:
    """Classify frozen Agent calls without using disclosures filed later.

    This is deliberately based on the weekly blind-test ledger rather than the
    current ticket table.  A positive call is classified from priority-fund
    disclosures that were already public at ``frozenAt``.  Absence therefore
    means "no qualifying disclosure in our captured point-in-time ledger", not
    proof that no investor held the company.
    """
    priority = priority_fund_names(leaders)
    scored = {(str(row.get("week") or ""), str(row.get("ticker") or "").upper(), str(row.get("action") or "")): row
              for row in (blind_results or {}).get("callOutcomes", [])}
    fund_rows = [row for row in comparison.get("observations", [])
                 if canonical_fund(str(row.get("fund") or ""), leaders) in priority
                 and row.get("direction") in {"bullish", "bearish"}]
    episodes: dict[tuple[str, str], dict] = {}
    for row in sorted((item for item in blind_ledger if item.get("system") == "serenity-agent"),
                      key=lambda item: (str(item.get("frozenAt") or item.get("week") or ""), str(item.get("week") or ""))):
        frozen = str(row.get("frozenAt") or row.get("week") or "")[:10]
        for call in row.get("calls", []):
            if call.get("action") not in POSITIVE_ACTIONS:
                continue
            ticker = str(call.get("ticker") or "").upper()
            key = (ticker, str(call.get("action")))
            # Repeated weekly calls with the same action are one continuing thesis.
            if key in episodes:
                continue
            visible = [item for item in fund_rows if str(item.get("ticker") or "").upper() == ticker
                       and str(item.get("visibleDate") or "") <= frozen]
            latest_by_fund = {}
            for item in sorted(visible, key=lambda value: str(value.get("visibleDate") or "")):
                latest_by_fund[canonical_fund(str(item.get("fund") or ""), leaders)] = item
            directions = {item.get("direction") for item in latest_by_fund.values()}
            if directions == {"bullish"}:
                cohort = "bothBullish"
            elif "bearish" in directions:
                cohort = "directionConflict"
            else:
                cohort = "agentOnly"
            episodes[key] = {
                "ticker": ticker,
                "action": call.get("action"),
                "frozenAt": frozen,
                "cohort": cohort,
                "visiblePriorityFunds": sorted(latest_by_fund),
                "horizons": (scored.get((str(row.get("week") or ""), ticker, str(call.get("action") or ""))) or {}).get("horizons", {}),
            }

    cohorts = {}
    for name in ("agentOnly", "bothBullish", "directionConflict"):
        rows = [row for row in episodes.values() if row["cohort"] == name]
        horizon_metrics = {}
        for horizon in HORIZONS:
            outcomes = []
            for row in rows:
                outcome = row.get("horizons", {}).get(str(horizon))
                if outcome:
                    outcomes.append({**outcome, "ticker": row["ticker"]})
            horizon_metrics[str(horizon)] = metrics(outcomes)
        cohorts[name] = {"frozenEpisodes": len(rows), "horizons": horizon_metrics,
                         "tickers": sorted(row["ticker"] for row in rows)}
    return {
        "method": "weekly Serenity blind ledger; only priority-fund disclosures visible on or before each freeze date",
        "limits": [
            "No captured filing is not proof that no fund owned the company.",
            "Repeated weekly same-action calls are collapsed into one continuing thesis episode.",
            "Outcomes remain empty until the frozen blind-test scorer reaches each horizon.",
        ],
        "cohorts": cohorts,
    }


def paired_blind_test(comparison: dict, blind_ledger: list[dict] | None = None,
                      leaders: dict | None = None, matched_controls: list[dict] | None = None,
                      blind_results: dict | None = None) -> dict:
    """Forward-only cohorts for fund/agent agreement at the disclosure date.

    Fund-origin and Agent-origin samples remain separate so a later filing can
    never be used to re-label an earlier Agent call.
    """
    episodes, _ = independent_fund_episodes(comparison)
    cohorts = {"bothBullish": [], "fundOnly": [], "directionConflict": []}
    for row in episodes:
        if row.get("pairingType") != "prior" or row.get("direction") == "neutral":
            continue
        agent_direction = row.get("serenityDirection") or "neutral"
        if row.get("direction") == "bullish" and agent_direction == "bullish":
            cohort = "bothBullish"
        elif agent_direction == "neutral":
            cohort = "fundOnly"
        elif agent_direction != row.get("direction"):
            cohort = "directionConflict"
        else:
            # Same-direction bearish observations do not answer the stock-pick
            # convergence question and remain outside these three cohorts.
            continue
        cohorts[cohort].append(row)

    results = {}
    for name, rows in cohorts.items():
        by_horizon = {}
        for horizon in HORIZONS:
            outcomes = []
            for row in rows:
                result = (row.get("horizons", {}).get(str(horizon)) or {}).get("fund")
                if result:
                    outcomes.append({**result, "ticker": row.get("ticker")})
            by_horizon[str(horizon)] = metrics(outcomes)
        results[name] = {"frozenEpisodes": len(rows), "horizons": by_horizon}
    agent_origin = agent_origin_cohorts(comparison, blind_ledger or [], leaders or {}, blind_results)
    controls = matched_controls or []
    return {
        "method": "fund disclosure visible date plus a Serenity verdict already frozen on or before that date",
        "cohorts": results,
        "agentOrigin": agent_origin,
        "agentOnly": agent_origin["cohorts"]["agentOnly"],
        "matchedControls": {
            "frozenPairs": len(controls),
            "pairs": controls,
            "status": "collecting" if controls else "waiting-for-next-forward-freeze",
        },
        "minimumForComparison": MIN_MATURE,
    }


def build(opinions: dict, comparison: dict, tickets: dict, leaders: dict, now: datetime,
          fund_history: dict | None = None, blind_ledger: list[dict] | None = None,
          matched_controls: list[dict] | None = None, blind_results: dict | None = None) -> dict:
    records = public_records(opinions, leaders) + fund_records(comparison)
    composite = priority_fund_composite(comparison, leaders)
    historical = historical_fund_records(fund_history or {}, leaders)
    selections = expert_selections(opinions, leaders)
    # A current SEC disclosure means the specialist is actively tracked even
    # when no 120-session result has matured yet.  Keep it in the table with a
    # zero-sample status instead of silently restricting coverage to the five
    # funds used by the original demo configuration.
    existing = {(row["type"], canonical_fund(row["id"], leaders)) for row in records}
    for sources in selections.values():
        for source in sources:
            identifier = canonical_fund(source["expert"], leaders)
            key = (source["expertType"], identifier)
            if key in existing:
                continue
            records.append({"id": identifier, "name": identifier, "type": source["expertType"],
                            "status": "insufficient-sample",
                            "pipeline": {"directionalSignals": 0, "mature120": 0, "waiting120": 0},
                            "horizons": {str(h): metrics([]) for h in HORIZONS}})
            existing.add(key)
    records.sort(key=lambda row: (row["type"], row["name"]))
    overlap = overlap_summary(selections, tickets, records, historical)
    convergence = top_choice_convergence(selections, tickets, records, historical, leaders)
    status_counts = {status: sum(row["status"] == status for row in records)
                     for status in ("qualified", "measured-not-qualified", "insufficient-sample")}
    fund_rows = [row for row in records if row["type"] == "specialist-fund"]
    _, raw_fund_disclosures = independent_fund_episodes(comparison)
    return {
        "schemaVersion": 2,
        "generatedAt": now.isoformat(timespec="seconds"),
        "method": (f"forward-only; 120-session primary horizon; qualification requires {MIN_MATURE} mature "
                   "ticker observations, positive signed excess vs XBI and at least 50% hit rate"),
        "limits": [
            "Overlap is corroboration, not proof of forecasting skill.",
            "Public calls require an exact quote and are scored only after discovery and freeze.",
            "SEC fund filings are delayed disclosures and do not reveal the manager's full thesis.",
            "Retrospective misses are diagnostic and never rewritten as live historical calls.",
        ],
        "summary": {"expertsTracked": len(records), **status_counts,
                    "historicalCandidates": sum(row["status"] == "historical-candidate" for row in historical),
                    "rawDirectionalFundDisclosures": raw_fund_disclosures,
                    "directionalFundSignals": sum((row.get("pipeline") or {}).get("directionalSignals", 0) for row in fund_rows),
                    "collapsedDuplicateDisclosures": sum((row.get("pipeline") or {}).get("collapsedDuplicates", 0) for row in fund_rows),
                    "matureFund120": sum((row.get("pipeline") or {}).get("mature120", 0) for row in fund_rows),
                    "waitingFund120": sum((row.get("pipeline") or {}).get("waiting120", 0) for row in fund_rows),
                    "compositeMature120": composite["pipeline"]["mature120"],
                    "compositeWaiting120": composite["pipeline"]["waiting120"],
                    "compositeStatus": composite["status"],
                    "observedResearchOverlap": len(overlap["observedResearchOverlap"]),
                    "qualifiedResearchOverlap": len(overlap["qualifiedResearchOverlap"])},
        "trackRecords": records,
        "topFundComposite": composite,
        "historicalTrackRecords": historical,
        "currentSelections": selections,
        "overlap": overlap,
        "topChoiceConvergence": convergence,
        "historicalComparison": historical_comparisons(comparison),
    }


def pct(value) -> str:
    return "—" if value is None else f"{value:+.1%}"


def render(payload: dict) -> str:
    summary, overlap = payload["summary"], payload["overlap"]
    lines = ["# 业界投资人 vs Serenity Agent", "",
             f"> 生成：{payload['generatedAt']}。追踪 {summary['expertsTracked']} 个投资人或基金；"
             f"正式合格 benchmark {summary['qualified']} 个；样本不足 {summary['insufficient-sample']} 个。", "",
             "同股重合只说明两套独立研究过程关注了同一家公司。它不能证明 Agent 正确，也不能替代收益、时机和回撤检验。", "",
             "## Benchmark 资格", "",
             f"预先固定的门槛：120 个交易日结果至少 {MIN_MATURE} 个，方向调整后平均超额 XBI 为正，方向命中率至少 50%。", "",
             f"基金样本管线：原始有方向披露 {summary.get('rawDirectionalFundDisclosures', 0)} 条；"
             f"折叠重复申报后独立论点 {summary.get('directionalFundSignals', 0)} 条；"
             f"去重 {summary.get('collapsedDuplicateDisclosures', 0)} 条；"
             f"已满 120 日 {summary.get('matureFund120', 0)} 条；等待成熟 {summary.get('waitingFund120', 0)} 条。", "",
             "| 投资人 / 基金 | 类型 | 等待120日 | 120日成熟 | 命中率 | 平均方向调整后超额 XBI | 平均最大回撤 | 状态 |",
             "|---|---|---:|---:|---:|---:|---:|---|"]
    labels = {"qualified": "合格", "measured-not-qualified": "已有样本但未通过", "insufficient-sample": "样本不足"}
    for row in payload["trackRecords"]:
        metric = row["horizons"][str(PRIMARY_HORIZON)]
        hit = "—" if metric["hitRate"] is None else f"{metric['hitRate']:.0%}"
        lines.append(f"| {row['name']} | {row['type']} | {(row.get('pipeline') or {}).get('waiting120', 0)} | {metric['samples']} | {hit} | "
                     f"{pct(metric['meanSignedExcessXbi'])} | {pct(metric['meanMaxDrawdown'])} | {labels[row['status']]} |")
    composite = payload.get("topFundComposite", {})
    if composite:
        pipeline = composite.get("pipeline", {})
        primary = (composite.get("horizons") or {}).get(str(PRIMARY_HORIZON), {})
        lines += ["", "## 预注册顶级基金组合", "",
                  "这一组合在读取结果前由配置中的顶级生命科学基金固定组成。多家基金对同一股票、同一方向的披露只算一个公司论点，避免把相关持仓重复当成独立样本。", "",
                  f"- 固定基金：{', '.join(composite.get('funds', [])) or '—'}。",
                  f"- 基金层独立披露事件：{pipeline.get('fundEpisodes', 0)}；合并后公司论点：{pipeline.get('independentTickerTheses', 0)}；跨基金重复折叠：{pipeline.get('collapsedCrossFundDuplicates', 0)}。",
                  f"- 至少两家顶级基金同期收敛：{pipeline.get('multiFundConsensus', 0)} 个论点。",
                  f"- 120 日成熟：{pipeline.get('mature120', 0)}；等待：{pipeline.get('waiting120', 0)}；当前状态：{labels.get(composite.get('status'), composite.get('status', '—'))}。",
                  f"- 成熟样本命中率：{'—' if primary.get('hitRate') is None else format(primary['hitRate'], '.0%')}；平均方向调整后超额 XBI：{pct(primary.get('meanSignedExcessXbi'))}。", ""]
    lines += ["", "## 历史候选 benchmark（尚非正式证明）", "",
              "历史回填可以补足样本，但当前研究只覆盖今天仍上市且能取得价格的公司，存在幸存者偏差。通过历史门槛的基金只标为候选，必须经过之后的独立检验期。", "",
              "| 基金 | 12个月样本 | 截尾平均超额 XBI | 跑赢 XBI | 状态 |", "|---|---:|---:|---:|---|"]
    historical_labels = {"historical-candidate": "历史候选", "historical-measured-not-qualified": "历史未通过",
                         "insufficient-sample": "样本不足"}
    for row in payload.get("historicalTrackRecords", []):
        hit = "—" if row["hitRate"] is None else f"{row['hitRate']:.0%}"
        lines.append(f"| {row['name']} | {row['samples']} | {pct(row['meanExcessXbi'])} | {hit} | {historical_labels[row['status']]} |")
    lines += ["", "## 当前独立重合", "",
              f"- 专家或基金当前披露覆盖：{', '.join(overlap['expertSelectionTickers']) or '—'}",
              f"- Agent research-ready：{', '.join(overlap['agentResearchReady']) or '—'}",
              f"- 观察到的同股重合：{', '.join(overlap['observedResearchOverlap']) or '—'}",
              f"- 来自合格 benchmark 的重合：{', '.join(overlap['qualifiedResearchOverlap']) or '—'}", ""]
    lines.insert(-1, f"- 来自历史候选 benchmark 的重合：{', '.join(overlap.get('provisionalResearchOverlap', [])) or '—'}")
    if not overlap["qualifiedResearchOverlap"]:
        lines.append("目前没有重合可以用作正式业绩证明，因为尚无投资人达到预设的成熟样本门槛。")
        lines.append("")
    convergence = payload.get("topChoiceConvergence", {})
    csum = convergence.get("summary", {})
    control = convergence.get("negativeControl", {})
    lines += ["## 我们的高优先候选 × 顶级专业基金", "",
              "先按 Serenity 原始证据和估值形成排名，再匹配基金披露；基金重合不会反过来提高排名、通过门槛或触发买入。", "",
              f"当前有 {csum.get('rankedResearchReady', 0)} 家已排名的 research-ready 候选；"
              f"其中 {csum.get('withAnySpecialist', 0)} 家与专业生命科学基金重合，"
              f"{csum.get('withPriorityFund', 0)} 家与重点基金名单重合。", "",
              "| 排名 | 公司 | Agent 动作 | 重点基金重合 | 其他专业基金 | 证据等级 |", "|---:|---|---|---|---|---|"]
    convergence_labels = {"qualified-benchmark-overlap": "正式合格 benchmark",
                          "historical-candidate-overlap": "历史候选，待留出期",
                          "priority-fund-overlap": "重点基金独立印证，业绩未验证",
                          "specialist-fund-overlap": "专业基金独立印证，业绩未验证",
                          "independent-agent-only": "暂无基金重合"}
    for row in convergence.get("choices", []):
        lines.append(f"| {row['rank']} | {row['ticker']} | {row.get('action') or '—'} | "
                     f"{', '.join(row['priorityFunds']) or '—'} | {', '.join(row['otherSpecialists']) or '—'} | "
                     f"{convergence_labels[row['convergenceLevel']]} |")
    lines += ["", "这里验证的是两套独立研究过程是否收敛，不是说基金持有就代表公司一定会上涨。", ""]
    if control:
        ready_rate = control.get("researchReadyRate")
        other_rate = control.get("otherRankedRate")
        p_value = control.get("oneSidedHypergeometricP")
        lines += ["### 负对照：重合是否高于普通候选", "",
                  f"- research-ready：{control.get('researchReadyPriorityMatches', 0)}/{control.get('researchReady', 0)}"
                  f"（{'—' if ready_rate is None else format(ready_rate, '.1%')}）与重点基金重合。",
                  f"- 其他已排名候选：{control.get('otherRankedPriorityMatches', 0)}/{control.get('otherRanked', 0)}"
                  f"（{'—' if other_rate is None else format(other_rate, '.1%')}）重合。",
                  f"- 单侧超几何检验 p = {'—' if p_value is None else format(p_value, '.3f')}；"
                  f"当前结论：{'尚无重合富集证据' if control.get('interpretation') == 'not-enriched' else '仅为探索性富集，仍需留出样本'}。", ""]
    history = payload["historicalComparison"]
    lines += ["## 事前时机与漏选", "",
              f"- 同方向且双方事前已有判断：{len(history['sameDirection'])} 次。",
              f"- 方向冲突：{len(history['directionConflicts'])} 次。",
              f"- 专家有方向、Agent 当时为中性：{len(history['agentNeutral'])} 次。",
              f"- 120 日后回看、专家看多且跑赢 XBI、Agent 当时未到 research-ready：{len(history['retrospectiveCoverageMisses'])} 次。",
              "- 最后一项只用于发现规则缺口，不会倒填为 Agent 当时已经知道。", ""]
    lines += ["## 审计纪律", ""]
    lines += [f"- {item}" for item in payload["limits"]]
    return "\n".join(lines) + "\n"


def main() -> None:
    now = datetime.now(timezone.utc)
    payload = build(load(OPINIONS, {}), load(FUND_COMPARISON, {}), load(TICKETS, {}), load(LEADERS, {}), now,
                    load(FUND_HISTORY, {}), load_jsonl(BLIND_LEDGER), load_jsonl(MATCHED_CONTROL_LEDGER),
                    load(BLIND_RESULTS, {}))
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
