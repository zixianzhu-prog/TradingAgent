from datetime import date, timedelta

import agent_vs_funds as avf


def days(n, start="2020-01-01"):
    d0 = date.fromisoformat(start)
    return [(d0 + timedelta(days=i)).isoformat() for i in range(n)]


def test_drawdown_is_largest_fall_from_running_peak():
    ds = days(20)
    xbi = {d: 100.0 for d in ds}
    prices = [10, 12, 9, 11, 13, 6.5, 7] + [7] * 13
    series = dict(zip(ds, prices))
    # entry is the first close after the visible date; horizon 10 covers the 13 -> 6.5 fall.
    assert avf.drawdown(series, xbi, ds[0], 10) == -0.5


def test_drawdown_not_matured_or_late_entry():
    ds = days(8)
    xbi = {d: 100.0 for d in ds}
    assert avf.drawdown({d: 1.0 for d in ds}, xbi, ds[0], 10) is None
    long = days(30)
    xbi = {d: 100.0 for d in long}
    assert avf.drawdown({long[-1]: 1.0}, xbi, long[0], 10) is None  # first price far after entry


def test_same_window_keeps_only_fund_positions_near_gate_dates():
    picks = [{"visible": "2022-06-30"}]
    funds = [{"visible": "2022-08-15"}, {"visible": "2022-12-31"}, {"visible": "2022-04-05"}]
    assert [f["visible"] for f in avf.same_window(picks, funds, 91)] == ["2022-08-15", "2022-04-05"]


def test_first_mover_uses_first_research_ready_date():
    ready = [{"ticker": "AAA", "visible": "2023-06-30"}, {"ticker": "AAA", "visible": "2022-06-30"},
             {"ticker": "BBB", "visible": "2022-06-30"}, {"ticker": "CCC", "visible": "2022-06-30"}]
    funds = [{"ticker": "AAA", "fund": "F", "visible": "2022-11-14"}, {"ticker": "BBB", "fund": "G", "visible": "2022-02-14"},
             {"ticker": "CCC", "fund": "H", "visible": "2024-02-14"}]
    out = {r["ticker"]: r["verdict"] for r in avf.first_mover(ready, funds)}
    assert out == {"AAA": "agent-first", "BBB": "fund-first", "CCC": "no-fund"}


def test_league_ranks_only_large_enough_groups():
    mk = lambda f, x: {"fund": f, "ticker": f + str(x), "outcomes": {"120": {"excess": x}, "252": None}, "drawdown": -0.1}
    funds = [mk("Big", 0.01 * i) for i in range(25)] + [mk("Small", 0.5)]
    agent = {"Agent research-ready": avf.summary([mk("A", -0.2) for _ in range(30)])}
    table = avf.league(funds, agent)
    assert [r["name"] for r in table if r.get("rank")] == ["Big", "Agent research-ready"]
    assert next(r for r in table if r["name"] == "Small").get("rank") is None


def test_live_record_counts_first_buy_or_starter_only(tmp_path):
    import json
    (tmp_path / "2026-11-30.json").write_text(json.dumps({"date": "2026-11-30", "tickets": {"AAA": {"action": "wait"}, "BBB": {"action": "buy", "limit": 5}}}))
    (tmp_path / "2026-12-01.json").write_text(json.dumps({"date": "2026-12-01", "tickets": {"AAA": {"action": "starter", "limit": 2}, "BBB": {"action": "buy"}}}))
    ds = days(10, "2026-11-28")
    px = {"XBI": {d: 100.0 for d in ds}, "AAA": {d: 10.0 + i for i, d in enumerate(ds)}, "BBB": {d: 10.0 for d in ds}}
    out = avf.live_record(tmp_path, [], px)
    assert [(r["ticker"], r["visible"]) for r in out["tickets"]] == [("BBB", "2026-11-30"), ("AAA", "2026-12-01")]
    assert out["tickets"][0]["excess"] == 0.0


def test_overlap_groups():
    ready = [{"ticker": "AAA", "visible": "2022-06-30"}, {"ticker": "BBB", "visible": "2022-06-30"}]
    funds = [{"ticker": "AAA", "visible": "2022-02-14"}, {"ticker": "CCC", "visible": "2022-08-15"}, {"ticker": "BBB", "visible": "2024-01-01"}]
    g = avf.overlap_groups(ready, funds, {("AAA", "2022-06-30")})
    assert [r["ticker"] for r in g["both"]] == ["AAA"] and [r["ticker"] for r in g["agentOnly"]] == ["BBB"]
    assert [e["ticker"] for e in g["fundOnly"]] == ["AAA", "CCC"][1:] and [r["ticker"] for r in g["bothInRange"]] == ["AAA"]
