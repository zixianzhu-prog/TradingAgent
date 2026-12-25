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
