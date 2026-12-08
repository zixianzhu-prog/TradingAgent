import mit_pos_sensitivity as mp


def test_area_mapping_puts_cancer_first():
    assert mp.area_of("Study in Bladder Cancer") == "肿瘤"
    assert mp.area_of("Phase 3 of OCU410 for Geographic Atrophy") == "眼科"
    assert mp.area_of("Trial in Type 2 Diabetes Mellitus") == "代谢/内分泌"
    assert mp.area_of("Duchenne Muscular Dystrophy gene editing") is None


def test_mit_odds_from_table_2():
    assert abs(mp.mit_odds("肿瘤", 1) - 0.034) < 1e-9 and abs(mp.mit_odds("眼科", 3) - 0.749) < 1e-9
    assert mp.mit_odds("肿瘤", 4) is None


def test_pos_source_switch_scales_rnpv(monkeypatch):
    import rnpv_valuation as rv
    company = {"phase": 2, "cashM": 100.0, "sharesM": 10.0, "burnPerYearM": 10.0, "marketCapM": 50.0, "price": 5.0,
               "lead": {"title": "Phase 2 study in metastatic breast cancer"}}
    peaks = {"bear": 100.0, "base": 500.0, "bull": 1000.0}
    monkeypatch.delenv("POS_SOURCE", raising=False)
    bio = rv.value(company, peaks)
    monkeypatch.setenv("POS_SOURCE", "mit")
    mit = rv.value(company, peaks)
    assert bio["posSource"] == "BIO 2011-2020" and mit["posSource"].startswith("MIT")
    assert abs(mit["approvalOdds"] - 0.067) < 0.001 and mit["valuePerShare"]["base"] < bio["valuePerShare"]["base"]
