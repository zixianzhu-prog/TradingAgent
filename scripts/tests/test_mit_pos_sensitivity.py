import mit_pos_sensitivity as mp


def test_area_mapping_puts_cancer_first():
    assert mp.area_of("Study in Bladder Cancer") == "肿瘤"
    assert mp.area_of("Phase 3 of OCU410 for Geographic Atrophy") == "眼科"
    assert mp.area_of("Trial in Type 2 Diabetes Mellitus") == "代谢/内分泌"
    assert mp.area_of("Duchenne Muscular Dystrophy gene editing") is None


def test_mit_odds_from_table_2():
    assert abs(mp.mit_odds("肿瘤", 1) - 0.034) < 1e-9 and abs(mp.mit_odds("眼科", 3) - 0.749) < 1e-9
    assert mp.mit_odds("肿瘤", 4) is None
