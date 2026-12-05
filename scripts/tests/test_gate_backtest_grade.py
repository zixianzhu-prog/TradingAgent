import gate_backtest_grade as gbg


def _g(**s):
    return {k: {"status": v} for k, v in s.items()}


def test_decision_mirrors_gate_engine_without_governance():
    base = dict(supply_chain_map="pass", customer_dependency="pass", earnings_validation="pass", counter_thesis="pass",
                chokepoint_evidence="partial", multi_node_control="partial")
    assert gbg.decision(_g(**base)) == "research-ready"
    assert gbg.decision(_g(**{**base, "earnings_validation": "partial"})) == "watch"
    assert gbg.decision(_g(**{**base, "chokepoint_evidence": "fail"})) == "reject"


def test_only_core_medical_ai_counts():
    assert gbg.is_ai_medicine({"verdict": "core", "use": "research_development"})
    assert gbg.is_ai_medicine({"verdict": "feature", "use": "medical_decision"})
    assert not gbg.is_ai_medicine({"verdict": "marketing", "use": "medical_decision"})
    assert not gbg.is_ai_medicine({"verdict": "core", "use": "other"})


def test_failed_ai_check_is_incomplete_not_non_ai(monkeypatch):
    monkeypatch.setattr(gbg.pcr, "filing_text", lambda url, allow_fetch=True: "Our machine learning platform designs drugs for patients with cancer today.")
    monkeypatch.setattr(gbg.cf, "ask", lambda *a, **k: None)
    c = {"ticker": "X", "company": "X", "filings": [{"form": "10-K", "filed": "2021-03-01", "url": "u1"}, {"form": "10-Q", "filed": "2021-05-01", "url": "u2"}]}
    assert gbg.ai_check(c, "sonnet") == {}
    assert gbg.grade(c, "sonnet")["decision"] == "incomplete"
