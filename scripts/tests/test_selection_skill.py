import selection_skill as ss


def row(day, group, ex, gap, in_range):
    return {"visible": day, "group": group, "status": "ok", "inRange": in_range, "gap": gap,
            "inRangeV3": in_range, "gapV3": gap, "outcomes": {"120": {"excess": ex}}}


def test_spearman_and_ties():
    assert ss.spearman([1, 2, 3, 4], [10, 20, 30, 40]) == 1.0
    assert ss.spearman([1, 2, 3, 4], [4, 3, 2, 1]) == -1.0
    assert ss.ranks([5, 5, 1]) == [2.5, 2.5, 1.0]


def test_analyse_decomposes_and_scores_cheapness():
    picks = []
    for day in ("2020-03-31", "2020-06-30", "2020-09-30", "2020-12-31", "2021-03-31", "2021-06-30"):
        picks += [row(day, "research-ready", 0.10, -0.5, True), row(day, "watch", -0.10, 0.5, False),
                  row(day, "watch", -0.20, 1.0, False), row(day, "reject", 0.0, 0.0, False),
                  row(day, "research-ready", -0.05, 0.2, False), row(day, "not-ai-medicine", 0.9, None, False)]
    out = ss.analyse(picks)
    d = out["decomposition"]
    assert round(d["agentVsXbi"], 4) == 0.10
    assert round(d["agentVsXbi"], 4) == round(d["sector"] + d["selection"], 4)
    assert out["ic"]["mean"] > 0.9            # cheaper companies did better on every date
    assert out["spread"]["positive"] == 6 and out["spread"]["p"] < 0.10
