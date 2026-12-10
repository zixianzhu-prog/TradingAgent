import gate_backtest_report as r

XBI = {"2021-06-30": 100.0, "2022-06-30": 80.0, "2023-06-30": 90.0}


def test_excess_kinds():
    s = {"2021-06-30": 10.0, "2022-06-30": 12.0}
    assert r.excess(s, XBI, "2021-06-30", 1, "2026-12-02") == ("ok", 1.2 - 0.8)
    kind, x = r.excess({"2021-06-30": 10.0, "2022-01-03": 2.0}, XBI, "2021-06-30", 1, "2026-12-02")
    assert kind == "ended" and abs(x - (0.2 - 0.8)) < 1e-9
    assert r.excess({}, XBI, "2021-06-30", 1, "2026-12-02")[0] == "no-price"
    assert r.excess(s, XBI, "2025-06-30", 3, "2026-12-02")[0] == "not-yet"


def test_evaluate_counts_missing_prices_per_group():
    snap = {"as_of": "2021-06-30", "companies": [
        {"ticker": "A", "gates": {"decision": "research-ready"}}, {"ticker": "B", "gates": {"decision": "research-ready"}},
        {"ticker": "C", "gates": {"decision": "not-ai-medicine"}}, {"ticker": "D", "gates": {}}]}
    prices = {"XBI": XBI, "A": {"2021-06-30": 10.0, "2022-06-30": 12.0}, "C": {"2021-06-30": 5.0, "2022-06-30": 4.0}}
    out = r.evaluate([snap], prices, "2026-12-02")["1"]
    assert out["research-ready"]["n"] == 1 and out["research-ready"]["noPrice"] == ["B@2021"]
    assert out["not-ai-medicine"]["n"] == 1 and out["research-ready"]["status"] == "样本不足"
    assert "| 1 年 | research-ready | 1 |" in r.render({"generatedAt": "t", "dates": ["2021-06-30"], "method": "m", "horizons": {"1": out}})


def test_non_medical_ai_is_kept_apart():
    snap = {"as_of": "2021-06-30", "companies": [{"ticker": "NVDA", "gates": {"decision": "not-ai-medicine", "ai": {"use": "other"}}}]}
    out = r.evaluate([snap], {"XBI": XBI, "NVDA": {"2021-06-30": 1.0, "2022-06-30": 3.0}}, "2026-12-02")["1"]
    assert out["non-medical-ai"]["n"] == 1 and out["not-ai-medicine"]["n"] == 0


def test_delisted_outcome_requires_baseline_and_precedes_horizon():
    snap = {"as_of": "2021-06-30", "companies": [
        {"ticker": "A", "gates": {"decision": "watch"}},
        {"ticker": "B", "gates": {"decision": "watch"}},
        {"ticker": "C", "gates": {"decision": "watch"}}]}
    prices = {"XBI": XBI, "A": {"2021-06-30": 10}, "B": {"2021-06-30": 10}}
    outcomes = {"A": {"kind": "acquired", "date": "2022-01-01", "price": 15},
                "B": {"kind": "unknown", "date": "2022-01-01", "price": None},
                "C": {"kind": "bankrupt", "date": "2022-01-01", "price": 0}}
    result = r.evaluate([snap], prices, "2026-12-02", outcomes)["1"]["watch"]
    a = next(row for row in result["rows"] if row["ticker"] == "A")
    assert a["filingEstimate"] and a["excess"] == 0.7
    assert "C@2021" in result["noPrice"]
    assert "B@2021" in result["noPrice"]


def test_robustness_date_and_ai_groups_and_bootstrap():
    snapshots = [{"as_of": day, "companies": [{"ticker": ticker, "gates": {"decision": "watch", "ai": {"verdict": label}}}]}
                 for day, ticker, label in [("2021-06-30", "A", "core"), ("2022-06-30", "B", "feature")]]
    prices = {"XBI": XBI, "A": {"2021-06-30": 10, "2022-06-30": 12}, "B": {"2022-06-30": 10, "2023-06-30": 11}}
    result = r.robustness(snapshots, prices, "2026-12-02")
    assert result["byDate"]["2021-06-30"]["1"]["watch"]["n"] == 1
    assert result["byAi"]["core"]["1"]["watch"]["n"] == 1
    assert result["byAi"]["feature"]["1"]["watch"]["n"] == 1
    rows = lambda n, reps=1: [{"ticker": f"T{i}", "excess": i / 10} for i in range(n) for _ in range(reps)]
    assert r.bootstrap_difference(rows(10), rows(10)) == r.bootstrap_difference(rows(10), rows(10))
    # Ten companies are needed for an interval; 30 rows from 3 companies are still 3 companies.
    assert r.bootstrap_difference(rows(9), rows(10))["interval90"] is None
    assert r.bootstrap_difference(rows(3, reps=10), rows(10))["interval90"] is None
    assert r.bootstrap_difference(rows(10), rows(10))["companies"] == [10, 10]
