from datetime import datetime, timezone

import expert_investor_benchmark as eb


def outcome(excess=0.1, hit=True, drawdown=-0.15):
    return {"signedExcessXbi": excess, "excessXbi": excess,
            "directionHit": hit, "maxDrawdown": drawdown}


def fund_observation(fund="Fund A", ticker="AAA", direction="bullish", decision="research-ready",
                     pairing="prior", horizons=None):
    return {"fund": fund, "ticker": ticker, "direction": direction, "visibleDate": "2026-01-02",
            "serenityReviewedAt": "2026-01-02", "serenityDecision": decision,
            "serenityDirection": "bullish" if decision == "research-ready" else "neutral",
            "pairingType": pairing,
            "horizons": horizons or {str(h): {"fund": outcome()} for h in eb.HORIZONS}}


def test_fund_requires_fixed_sample_and_positive_performance():
    comparison = {"observations": [fund_observation(ticker=f"A{i}") for i in range(eb.MIN_MATURE)]}
    record = eb.fund_records(comparison)[0]
    assert record["status"] == "qualified"
    assert record["horizons"]["120"]["samples"] == eb.MIN_MATURE
    assert record["pipeline"] == {"rawDirectionalDisclosures": eb.MIN_MATURE,
                                  "directionalSignals": eb.MIN_MATURE, "collapsedDuplicates": 0,
                                  "mature120": eb.MIN_MATURE, "waiting120": 0}

    too_small = {"observations": comparison["observations"][:-1]}
    assert eb.fund_records(too_small)[0]["status"] == "insufficient-sample"

    losing = {"observations": [fund_observation(
        ticker=f"L{i}", horizons={str(h): {"fund": outcome(-0.1, False)} for h in eb.HORIZONS}
    ) for i in range(eb.MIN_MATURE)]}
    assert eb.fund_records(losing)[0]["status"] == "measured-not-qualified"


def test_overlap_is_split_between_observed_and_qualified():
    opinions = {"fund13FSignals": [
        {"fund": "Fund A", "ticker": "AAA", "filed": "2026-11-16", "change": "new", "url": "u"},
        {"fund": "Fund B", "ticker": "BBB", "filed": "2026-11-16", "change": "held", "url": "u"},
    ]}
    selections = eb.expert_selections(opinions)
    tickets = {"tickets": [
        {"ticker": "AAA", "serenityDecision": "research-ready", "action": "buy"},
        {"ticker": "BBB", "serenityDecision": "research-ready", "action": "wait"},
    ]}
    records = [
        {"type": "specialist-fund", "id": "Fund A", "status": "qualified"},
        {"type": "specialist-fund", "id": "Fund B", "status": "insufficient-sample"},
    ]
    result = eb.overlap_summary(selections, tickets, records)
    assert result["observedResearchOverlap"] == ["AAA", "BBB"]
    assert result["qualifiedResearchOverlap"] == ["AAA"]
    assert result["qualifiedActionableOverlap"] == ["AAA"]


def test_retrospective_miss_is_never_called_live_overlap():
    rows = [fund_observation(
        ticker="MISS", decision="watch", pairing="regrade",
        horizons={"20": {"fund": None}, "60": {"fund": None}, "120": {"fund": outcome(0.25)}}
    )]
    result = eb.historical_comparisons({"observations": rows})
    assert result["sameDirection"] == []
    assert result["agentNeutral"] == []  # retrospective rows never enter the live timing comparison
    assert result["retrospectiveCoverageMisses"][0]["ticker"] == "MISS"


def test_neutral_agent_is_not_mislabeled_as_direction_conflict():
    result = eb.historical_comparisons({"observations": [fund_observation(decision="watch")]})
    assert result["directionConflicts"] == []
    assert result["agentNeutral"][0]["ticker"] == "AAA"


def test_build_reports_no_formal_proof_when_every_sample_is_small():
    comparison = {"observations": [fund_observation()]}
    opinions = {"fund13FSignals": [
        {"fund": "Fund A", "ticker": "AAA", "filed": "2026-11-16", "change": "new", "url": "u"}
    ]}
    tickets = {"tickets": [{"ticker": "AAA", "serenityDecision": "research-ready", "action": "buy"}]}
    result = eb.build(opinions, comparison, tickets, {"publicOpinion": []},
                      datetime(2026, 12, 11, tzinfo=timezone.utc))
    assert result["summary"]["qualified"] == 0
    assert result["overlap"]["observedResearchOverlap"] == ["AAA"]
    assert result["overlap"]["qualifiedResearchOverlap"] == []


def test_build_tracks_current_specialists_even_without_mature_outcomes():
    opinions = {"fund13FSignals": [
        {"fund": "EcoR1 Capital", "ticker": "AAA", "filed": "2026-11-16", "change": "new", "url": "u"}
    ]}
    result = eb.build(opinions, {"observations": []}, {"tickets": []}, {"publicOpinion": []},
                      datetime(2026, 12, 11, tzinfo=timezone.utc))
    record = next(row for row in result["trackRecords"] if row["name"] == "EcoR1 Capital")
    assert record["status"] == "insufficient-sample"
    assert record["horizons"]["120"]["samples"] == 0


def test_fund_pipeline_counts_directional_waiting_samples():
    observations = [fund_observation(ticker="A", horizons={"20": {"fund": outcome()}, "60": {"fund": None},
                                                            "120": {"fund": None}}),
                    fund_observation(ticker="B")]
    record = eb.fund_records({"observations": observations})[0]
    assert record["pipeline"] == {"rawDirectionalDisclosures": 2, "directionalSignals": 2,
                                  "collapsedDuplicates": 0, "mature120": 1, "waiting120": 1}


def test_repeated_same_direction_disclosure_is_one_thesis_episode():
    first = fund_observation(ticker="AAA")
    second = fund_observation(ticker="AAA")
    second.update({"visibleDate": "2026-03-31", "source": "13F"})
    reversal = fund_observation(ticker="AAA", direction="bearish")
    reversal.update({"visibleDate": "2026-06-30", "source": "13F"})
    record = eb.fund_records({"observations": [first, second, reversal]})[0]
    assert record["pipeline"]["rawDirectionalDisclosures"] == 3
    assert record["pipeline"]["directionalSignals"] == 2
    assert record["pipeline"]["collapsedDuplicates"] == 1


def test_top_fund_composite_collapses_same_company_across_funds():
    first = fund_observation(fund="RA Capital", ticker="AAA")
    second = fund_observation(fund="Baker Brothers", ticker="AAA")
    second["visibleDate"] = "2026-01-03"
    third = fund_observation(fund="Perceptive Advisors", ticker="BBB")
    leaders = {"capitalBehavior": [
        {"name": "RA Capital", "aliases": []},
        {"name": "Baker Brothers", "aliases": []},
        {"name": "Perceptive Advisors", "aliases": []},
    ]}
    composite = eb.priority_fund_composite({"observations": [first, second, third]}, leaders)
    assert composite["pipeline"] == {
        "fundEpisodes": 3,
        "independentTickerTheses": 2,
        "collapsedCrossFundDuplicates": 1,
        "multiFundConsensus": 1,
        "mature120": 2,
        "waiting120": 0,
    }
    assert composite["status"] == "insufficient-sample"
    aaa = next(row for row in composite["episodes"] if row["ticker"] == "AAA")
    assert aaa["funds"] == ["Baker Brothers", "RA Capital"]


def test_top_fund_composite_uses_same_fixed_qualification_threshold():
    leaders = {"capitalBehavior": [{"name": "RA Capital", "aliases": []}]}
    observations = [fund_observation(fund="RA Capital", ticker=f"A{i}") for i in range(eb.MIN_MATURE)]
    composite = eb.priority_fund_composite({"observations": observations}, leaders)
    assert composite["status"] == "qualified"
    assert composite["horizons"]["120"]["samples"] == eb.MIN_MATURE


def test_paired_blind_test_never_backfills_post_event_agent_reviews():
    both = fund_observation(ticker="BOTH")
    fund_only = fund_observation(ticker="FUND", decision="watch")
    conflict = fund_observation(ticker="CONFLICT")
    conflict["serenityDirection"] = "bearish"
    post = fund_observation(ticker="POST", pairing="subsequent")
    result = eb.paired_blind_test({"observations": [both, fund_only, conflict, post]})
    cohorts = result["cohorts"]
    assert cohorts["bothBullish"]["frozenEpisodes"] == 1
    assert cohorts["fundOnly"]["frozenEpisodes"] == 1
    assert cohorts["directionConflict"]["frozenEpisodes"] == 1
    assert all(row["horizons"]["120"]["samples"] == 1 for row in cohorts.values())
    assert result["agentOnly"]["frozenEpisodes"] == 0


def test_agent_origin_cohort_uses_only_fund_disclosures_visible_at_freeze():
    ledger = [{"week": "2026-01-05", "frozenAt": "2026-01-06T12:00:00+00:00",
               "system": "serenity-agent", "calls": [
                   {"ticker": "ONLY", "action": "buy"},
                   {"ticker": "BOTH", "action": "starter"},
                   {"ticker": "LATER", "action": "buy"},
               ]}]
    observations = [
        fund_observation(fund="RA Capital", ticker="BOTH"),
        {**fund_observation(fund="RA Capital", ticker="LATER"), "visibleDate": "2026-02-01"},
    ]
    leaders = {"capitalBehavior": [{"name": "RA Capital", "aliases": []}]}
    result = eb.agent_origin_cohorts({"observations": observations}, ledger, leaders)
    assert result["cohorts"]["agentOnly"]["tickers"] == ["LATER", "ONLY"]
    assert result["cohorts"]["bothBullish"]["tickers"] == ["BOTH"]


def test_repeated_agent_weekly_call_is_one_continuing_episode():
    ledger = [
        {"week": "2026-01-05", "frozenAt": "2026-01-06T12:00:00+00:00",
         "system": "serenity-agent", "calls": [{"ticker": "AAA", "action": "buy"}]},
        {"week": "2026-01-12", "frozenAt": "2026-01-13T12:00:00+00:00",
         "system": "serenity-agent", "calls": [{"ticker": "AAA", "action": "buy"}]},
    ]
    result = eb.agent_origin_cohorts({"observations": []}, ledger, {})
    assert result["cohorts"]["agentOnly"]["frozenEpisodes"] == 1


def test_convergence_has_ranked_negative_control():
    selections = {
        "AAA": [{"expertType": "specialist-fund", "expert": "RA Capital", "ticker": "AAA"}],
        "CCC": [{"expertType": "specialist-fund", "expert": "RA Capital", "ticker": "CCC"}],
    }
    tickets = {"tickets": [
        {"ticker": "AAA", "rank": 1, "serenityDecision": "research-ready"},
        {"ticker": "BBB", "rank": 2, "serenityDecision": "research-ready"},
        {"ticker": "CCC", "rank": 3, "serenityDecision": "watch"},
        {"ticker": "DDD", "rank": 4, "serenityDecision": "watch"},
    ]}
    leaders = {"capitalBehavior": [{"name": "RA Capital", "aliases": ["RA Capital"]}]}
    result = eb.top_choice_convergence(selections, tickets, [], [], leaders)
    control = result["negativeControl"]
    assert control["researchReadyPriorityMatches"] == 1
    assert control["otherRankedPriorityMatches"] == 1
    assert control["interpretation"] == "not-enriched"


def test_public_call_score_uses_public_field_names():
    opinions = {"scores": [{"leaderId": "critic", "horizon": 120, "signedExcess": 0.2,
                             "directionCorrect": True, "maxDrawdown": -0.1}]}
    leaders = {"publicOpinion": [{"id": "critic", "name": "Critic"}]}
    record = eb.public_records(opinions, leaders)[0]
    metric = record["horizons"]["120"]
    assert metric["samples"] == 1
    assert metric["meanSignedExcessXbi"] == 0.2
    assert metric["hitRate"] == 1


def test_historical_candidate_is_provisional_not_formally_qualified():
    history = {"funds": {"RA Capital": {"12m": {"n": 25, "mean": 0.12, "median": 0.05,
                                                        "beatXbi": 0.6, "severeLoss": 0.1}}}}
    records = eb.historical_fund_records(history, {"capitalBehavior": [
        {"id": "ra", "name": "RA Capital", "aliases": ["RA Capital"]}
    ]})
    assert records[0]["status"] == "historical-candidate"
    assert records[0]["status"] != "qualified"


def test_historical_candidate_overlap_is_separate():
    opinions = {"fund13FSignals": [
        {"fund": "Perceptive", "ticker": "AAA", "filed": "2026-11-16", "change": "new", "url": "u"}
    ]}
    leaders = {"capitalBehavior": [{"id": "p", "name": "Perceptive Advisors", "aliases": ["Perceptive"]}]}
    selections = eb.expert_selections(opinions, leaders)
    tickets = {"tickets": [{"ticker": "AAA", "serenityDecision": "research-ready", "action": "buy"}]}
    historical = [{"type": "specialist-fund", "id": "Perceptive Advisors", "status": "historical-candidate"}]
    result = eb.overlap_summary(selections, tickets, [], historical)
    assert result["provisionalResearchOverlap"] == ["AAA"]
    assert result["qualifiedResearchOverlap"] == []


def test_top_choice_convergence_ranks_first_and_marks_priority_fund_separately():
    selections = {"AAA": [{"expertType": "specialist-fund", "expert": "RA Capital", "ticker": "AAA",
                            "visibleDate": "2026-11-16", "source": "13F", "sourceUrl": "u"}],
                  "BBB": [{"expertType": "specialist-fund", "expert": "EcoR1 Capital", "ticker": "BBB",
                            "visibleDate": "2026-11-16", "source": "13F", "sourceUrl": "u"}]}
    tickets = {"tickets": [
        {"ticker": "BBB", "company": "B", "rank": 2, "serenityDecision": "research-ready", "action": "wait"},
        {"ticker": "AAA", "company": "A", "rank": 1, "serenityDecision": "research-ready", "action": "buy"},
        {"ticker": "CCC", "company": "C", "rank": None, "serenityDecision": "research-ready", "action": "wait"},
    ]}
    leaders = {"capitalBehavior": [{"id": "ra", "name": "RA Capital", "aliases": ["RA Capital"]}]}
    result = eb.top_choice_convergence(selections, tickets, [], [], leaders)
    assert [row["ticker"] for row in result["choices"]] == ["AAA", "BBB"]
    assert result["choices"][0]["convergenceLevel"] == "priority-fund-overlap"
    assert result["choices"][1]["convergenceLevel"] == "specialist-fund-overlap"
    assert result["summary"] == {"rankedResearchReady": 2, "withAnySpecialist": 2,
                                  "withPriorityFund": 1, "withQualifiedBenchmark": 0}
