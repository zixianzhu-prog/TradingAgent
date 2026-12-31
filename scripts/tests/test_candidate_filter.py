from candidate_filter import ai_sentences, check


def base(**kw):
    c = {"track": "ai", "aiProduct": {"verdict": "core", "use": "medical_decision"}, "fdaAiDevices": 1, "revenueM": 50,
         "dealOrInd": False, "trials": 0, "marketCapM": 500, "advUsdM": 3, "price": 10, "runwayMonths": 30, "raisedM": 20,
         "segment": "Diagnostics"}
    c.update(kw)
    return c


def test_clean_company_passes():
    assert check(base())["pass"]


def test_marketing_ai_fails_first_check():
    r = check(base(aiProduct={"verdict": "marketing", "use": "other"}))
    assert not r["pass"] and r["firstFailure"].startswith("AI is marketing")


def test_drug_track_skips_ai_but_needs_evidence_and_survival():
    r = check(base(track="drug", aiProduct=None, fdaAiDevices=0, revenueM=0, dealOrInd=True))
    assert r["pass"]
    r = check(base(track="drug", aiProduct=None, fdaAiDevices=0, revenueM=0, dealOrInd=False, trials=0))
    assert not r["pass"] and "no FDA device" in r["firstFailure"]


def test_survival_flags_runway_price_dilution():
    r = check(base(runwayMonths=3, price=0.8, raisedM=600))
    d = next(x for x in r["checks"] if x["check"] == "survivable")["detail"]
    assert "cash for 3 months" in d and "delisting" in d and "120%" in d


def test_tradable_threshold():
    assert not check(base(marketCapM=40))["pass"]
    assert not check(base(advUsdM=0.2))["pass"]


def test_ai_sentences_pick_only_ai_text():
    text = "We sell beds to hospitals across the region. Our machine learning model reads chest CT scans for nodules."
    assert ai_sentences(text) == ["Our machine learning model reads chest CT scans for nodules."]


def test_feature_ai_needs_fda_device():
    assert not check(base(aiProduct={"verdict": "feature", "use": "research_development"}, fdaAiDevices=0))["pass"]
    assert check(base(aiProduct={"verdict": "feature", "use": "clinical_workflow"}, fdaAiDevices=2))["pass"]


def test_queue_is_ai_only():
    import candidate_filter as cf
    passed = [{"ticker": "IRD", "track": "drug", "marketCapM": 400}, {"ticker": "CARL", "track": "ai", "marketCapM": 500},
              {"ticker": "ISRG", "track": "ai", "marketCapM": 150000}]
    assert cf.deep_review_queue(passed) == ["CARL"]


def test_registered_studies_count_any_phase(monkeypatch, tmp_path):
    import json
    import candidate_filter as cf
    import small_cap_stage as scs
    monkeypatch.setattr(scs, "TRIALS_CACHE", tmp_path)
    monkeypatch.setattr(scs, "clinical_stage", lambda name, fetch: {"trials": 0})
    study = lambda sponsor, start, status="RECRUITING", phases=None: {"protocolSection": {
        "sponsorCollaboratorsModule": {"leadSponsor": {"name": sponsor}}, "statusModule": {"overallStatus": status, "startDateStruct": {"date": start}},
        "designModule": {"phases": phases or []}}}
    (tmp_path / "freenome.json").write_text(json.dumps([study("Freenome Holdings Inc.", "2023-11-28"), study("Freenome Holdings Inc.", "2022-02-15", "COMPLETED"),
                                                        study("Freenome Holdings Inc.", "2024-01-01", "WITHDRAWN"), study("Other Lab", "2024-01-01")]))
    assert cf.own_registered_studies("Freenome, Inc.") == 2      # no drug phase, still registered clinical evidence


def test_queue_keeps_slots_for_names_never_regraded():
    import candidate_filter as cf
    n = cf.QUEUE_SIZE
    passed = [{"ticker": f"T{i}", "track": "ai", "marketCapM": 500} for i in range(n + 2)] + [{"ticker": "NEW", "track": "ai", "marketCapM": 900}]
    regraded = {f"T{i}" for i in range(n + 2)}
    q = cf.deep_review_queue(passed, regraded)
    assert q[:n] == [f"T{i}" for i in range(n)] and q[n:] == ["NEW"]
    assert cf.deep_review_queue(passed) == [f"T{i}" for i in range(n)]   # old behaviour without the re-grade set


def test_micro_tradability_requires_source_and_20_day_volume():
    assert check(base(marketCapM=100, microCapEligible=True, adv20UsdM=0.5))["pass"]
    unknown = check(base(marketCapM=100, microCapEligible=True, adv20UsdM=None))
    assert unknown["pass"] and "unknown" in next(x for x in unknown["checks"] if x["check"] == "tradable")["detail"]
    assert not check(base(marketCapM=100, microCapEligible=True, adv20UsdM=0.499))["pass"]
    assert not check(base(marketCapM=100, microCapEligible=False))["pass"]
    assert not check(base(marketCapM=49, microCapEligible=True, adv20UsdM=1))["pass"]


def test_ties_at_the_cut_off_go_to_incumbents():
    import candidate_filter as cf
    passed = [{"ticker": f"T{i:02d}", "track": "ai", "marketCapM": 500, "completeness": 90} for i in range(cf.QUEUE_SIZE - 1)]
    tied = [{"ticker": t, "track": "ai", "marketCapM": 500, "completeness": 77} for t in ("BFLY", "HNGE")]
    incumbents = {"HNGE"}
    ordered = passed + sorted(tied, key=lambda c: (-c["completeness"], c["ticker"] not in incumbents, c["ticker"]))
    assert cf.deep_review_queue(ordered)[-1] == "HNGE"
