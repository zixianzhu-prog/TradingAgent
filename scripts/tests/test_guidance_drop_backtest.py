import guidance_drop_backtest as g


def test_health_sic_and_ticker():
    assert g.health_sic(["2834"]) and g.health_sic(["8071"]) and not g.health_sic(["2800"])
    assert g.ticker_of("Caris Life Sciences, Inc.  (CAI)  (CIK 0002019410)") == "CAI"


def test_outcome_flags_a_drop_and_measures_from_day_20():
    days = [f"2024-01-{d:02d}" for d in range(1, 32)] + [f"2024-02-{d:02d}" for d in range(1, 29)]
    xbi = {d: 100.0 for d in days}
    stock = {d: (100.0 if d < "2024-01-05" else 80.0) for d in days}
    for d in days[-10:]:
        stock[d] = 88.0
    row = g.outcome({"ticker": "AAA", "filed": "2024-01-05", "url": "u", "quote": "q", "company": "A"}, {"AAA": stock, "XBI": xbi})
    assert row["drop"] and abs(row["move20"] + 0.2) < 1e-9


def test_summary_interval():
    s = g.summary([0.1] * 20)
    assert s["n"] == 20 and s["median"] == 0.1 and s["ci90"] == (0.1, 0.1)
