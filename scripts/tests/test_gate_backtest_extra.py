import gate_backtest_extra as gx


def pick(t, visible, excess, group="research-ready", in_range=True, v3=True):
    return {"ticker": t, "visible": visible, "group": group, "status": "ok", "inRange": in_range, "inRangeV3": v3,
            "outcomes": {"120": {"excess": excess}, "252": None}, "drawdown": None}


def test_company_values_one_per_company():
    rows = [pick("A", "2016-03-31", 0.1), pick("A", "2016-06-30", 0.3), pick("B", "2016-03-31", -0.2)]
    assert sorted(gx.company_values(rows)) == [-0.2, 0.2]


def test_compare_splits_in_and_above_and_windows_funds():
    picks = [pick("A", "2016-03-31", 0.1), pick("B", "2016-03-31", -0.4, in_range=False, v3=False),
             pick("C", "2016-03-31", 0.0, group="watch")]
    funds = [{"ticker": "F", "visible": "2016-04-15", "outcomes": {"120": {"excess": -0.05}, "252": None}, "drawdown": None},
             {"ticker": "G", "visible": "2017-04-15", "outcomes": {"120": {"excess": 0.5}, "252": None}, "drawdown": None}]
    out = gx.compare(picks, funds)
    assert out["researchReady"] == 2
    assert out["v1"]["in"]["n"] == 1 and out["v1"]["above"]["n"] == 1
    assert out["funds"]["n"] == 1          # only the fund entry within 91 days of the date
    assert out["v1"]["pFunds"] is None     # fewer than 10 a side: no test
