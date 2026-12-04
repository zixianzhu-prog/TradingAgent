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
