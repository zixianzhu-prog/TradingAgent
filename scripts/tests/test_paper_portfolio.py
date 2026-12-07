from datetime import datetime, timezone

import pytest

import paper_portfolio as pp


def prices(ticker, values):
    return [{"date": day, "open": opening, "close": close} for day, opening, close in values]


def test_snapshot_executes_next_session_and_respects_frozen_limit():
    ledger = [
        {"date": "2026-01-02", "ticker": "AAA", "action": "starter", "positionPct": 0.10, "limitPrice": 11},
        {"date": "2026-01-02", "ticker": "BBB", "action": "buy", "positionPct": 0.20, "limitPrice": 19},
        {"date": "2026-01-02", "ticker": "WAIT", "action": "wait", "positionPct": 0.50, "limitPrice": 99},
    ]
    market = {
        "AAA": prices("AAA", [("2026-01-02", 9, 9), ("2026-01-05", 10, 11), ("2026-01-06", 11, 12)]),
        "BBB": prices("BBB", [("2026-01-02", 18, 18), ("2026-01-05", 18, 20), ("2026-01-06", 19, 19)]),
        "WAIT": prices("WAIT", [("2026-01-05", 5, 5), ("2026-01-06", 5, 5)]),
        "XBI": prices("XBI", [("2026-01-02", 100, 100), ("2026-01-05", 100, 100), ("2026-01-06", 100, 100)]),
    }
    payload = pp.build(ledger, market, datetime(2026, 1, 7, tzinfo=timezone.utc))
    trades = payload["agent"]["trades"]
    assert all(row["date"] == "2026-01-05" for row in trades)
    assert next(row for row in trades if row["ticker"] == "AAA")["status"] == "filled"
    assert next(row for row in trades if row["ticker"] == "BBB")["status"] == "limit-not-reached"
    assert not any(row["ticker"] == "WAIT" for row in trades)
    # 10% bought at 10 plus slippage and commission, then marked at 11.
    assert payload["agent"]["daily"][0]["nav"] == pytest.approx(1.00989)


def test_weight_change_trades_and_contributions_reconcile_to_nav():
    ledger = [
        {"date": "2026-01-02", "ticker": "AAA", "action": "buy", "positionPct": 0.20, "limitPrice": 100},
        {"date": "2026-01-05", "ticker": "AAA", "action": "wait", "positionPct": 0, "limitPrice": 100},
    ]
    market = {
        "AAA": prices("AAA", [("2026-01-02", 10, 10), ("2026-01-05", 10, 11), ("2026-01-06", 12, 12)]),
        "XBI": prices("XBI", [("2026-01-02", 100, 100), ("2026-01-05", 100, 100), ("2026-01-06", 100, 100)]),
    }
    payload = pp.build(ledger, market)
    sides = [row["side"] for row in payload["agent"]["trades"] if row["status"] == "filled"]
    assert sides == ["buy", "sell"]
    assert payload["agent"]["turnover"] > 0.39
    assert sum(payload["agent"]["contributions"].values()) == pytest.approx(payload["agent"]["cumulativeReturn"])


def test_benchmarks_are_deterministic_and_under_60_sessions_is_observation_only():
    ledger = [
        {"date": "2026-01-02", "ticker": "AAA", "action": "buy", "positionPct": 0.10, "limitPrice": 20},
        {"date": "2026-01-02", "ticker": "BBB", "action": "starter", "positionPct": 0.05, "limitPrice": 20},
        {"date": "2026-01-02", "ticker": "CCC", "action": "wait", "positionPct": 0, "limitPrice": 20},
    ]
    days = [("2026-01-02", 10, 10), ("2026-01-05", 10, 10), ("2026-01-06", 10, 11)]
    market = {ticker: prices(ticker, days) for ticker in ("AAA", "BBB", "CCC")}
    market["XBI"] = prices("XBI", [(day, 100, 101 if day == "2026-01-06" else 100) for day, _, _ in days])
    first = pp.build(ledger, market)
    second = pp.build(ledger, market)
    assert first["random"]["trades"] == second["random"]["trades"]
    assert len([row for row in first["random"]["trades"] if row["status"] == "filled"]) == 2
    assert first["xbi"]["trades"][0]["weightTarget"] == pytest.approx(0.15)
    assert first["status"] == "样本不足，仅供观察"
    assert "样本不足，仅供观察" in pp.render(first)
