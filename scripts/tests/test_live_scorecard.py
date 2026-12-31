import json

import live_scorecard as ls


def test_first_days_and_wait_control(tmp_path):
    snaps = [("2026-11-30", {"A": {"action": "buy"}, "B": {"action": "wait"}, "C": {"action": "wait"}}),
             ("2026-12-01", {"A": {"action": "wait"}, "B": {"action": "buy"}, "C": {"action": "wait"}})]
    for d, t in snaps:
        (tmp_path / f"{d}.json").write_text(json.dumps({"date": d, "tickets": t}))
    picks, waits, latest, start = ls.first_days(tmp_path)
    assert start == "2026-11-30"
    assert {t: r["visible"] for t, r in picks.items()} == {"A": "2026-11-30", "B": "2026-12-01"}
    assert set(waits) == {"C"}  # companies that later became buys are not in the control (pre-registered 2026-12-20)
    assert latest["A"] == "wait"


def test_measure_from_next_close():
    xbi = {"2026-11-30": 100, "2026-12-01": 100, "2026-12-02": 110}
    s = {"2026-11-30": 9, "2026-12-01": 10, "2026-12-02": 12}
    m = ls.measure({"visible": "2026-11-30"}, s, xbi)
    assert m["entry"] == "2026-12-01" and m["excess"] == 0.1 and m["sessions"] == 1


def test_pool_group_compares_only_picks_from_the_same_period(tmp_path):
    snaps = [("2026-11-30", {"tickets": {"A": {"action": "buy"}}}),
             ("2026-12-01", {"tickets": {"A": {"action": "buy"}, "B": {"action": "buy"}}, "pool": ["A", "B", "C"]})]
    for d, s in snaps:
        (tmp_path / f"{d}.json").write_text(json.dumps({"date": d, **s}))
    picks, waits, latest, start = ls.first_days(tmp_path)
    pool = ls.first_pool_days(tmp_path)
    assert {t: r["visible"] for t, r in pool.items()} == {"A": "2026-12-01", "B": "2026-12-01", "C": "2026-12-01"}
    days = ["2026-11-30", "2026-12-01", "2026-12-02", "2026-12-03"]
    px = {"XBI": dict(zip(days, [100, 100, 100, 100])), "A": dict(zip(days, [10, 10, 10, 13])),
          "B": dict(zip(days, [10, 10, 10, 12])), "C": dict(zip(days, [10, 10, 10, 9]))}
    out = ls.build(px, [], picks, waits, latest, start, None, pool)
    assert out["pool"]["agentSamePeriod"]["n"] == 1  # A was a pick before the pool began; only B counts
    assert out["pool"]["n"] == 3 and out["pool"]["median"] == 0.2 and out["pool"]["selection"] == 0.0
    assert "候选池对照" in ls.render(out)
