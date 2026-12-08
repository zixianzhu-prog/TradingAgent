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
    # BBB opened at 18, under its 19 limit: a day limit order fills at the open even though it closed at 20
    assert next(row for row in trades if row["ticker"] == "BBB")["status"] == "filled"
    assert not any(row["ticker"] == "WAIT" for row in trades)
    # 10% AAA bought at 10 and 20% BBB at 18, each plus 10 bp slippage and commission, marked at 11 and 20.
    expected = 1 + 0.10 / 10 * (11 - 10.01) + 0.20 / 18 * (20 - 18.018) - 2e-5   # shares sized at the open
    assert payload["agent"]["daily"][0]["nav"] == pytest.approx(expected)


def test_weight_change_trades_and_contributions_reconcile_to_nav():
    ledger = [
        {"date": "2026-01-02", "ticker": "AAA", "action": "buy", "positionPct": 0.20, "limitPrice": 100},
        {"date": "2026-01-05", "ticker": "AAA", "action": "avoid", "positionPct": 0, "limitPrice": 100},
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


def test_limit_order_fills_like_a_real_day_limit_order():
    assert pp.limit_fill((10.0, 12.0, 9.5), 11.0) == pytest.approx(10.01)     # open under limit: open + slippage
    assert pp.limit_fill((10.99, 12.0, 10.5), 11.0) == pytest.approx(11.0)    # slippage never above the limit
    assert pp.limit_fill((12.0, 12.5, 10.8), 11.0) == pytest.approx(11.0)     # gapped up, traded down to the limit
    assert pp.limit_fill((12.0, 11.5, 11.2), 11.0) is None                    # never reached the limit
    assert pp.limit_fill((10.0, 12.0, None), 11.0) == pytest.approx(10.01)    # no low: the open rule still holds
    assert pp.limit_fill((110.0, 99.0, None), 100.0) == pytest.approx(100.0)  # close under limit proves it traded there
    assert pp.limit_fill((110.0, 105.0, None), 100.0) is None


def test_small_drift_is_not_rebalanced():
    ledger = [
        {"date": "2026-01-02", "ticker": "AAA", "action": "buy", "positionPct": 0.10, "limitPrice": 100},
        {"date": "2026-01-05", "ticker": "AAA", "action": "buy", "positionPct": 0.10, "limitPrice": 100},
    ]
    rows = [("2026-01-02", 10, 10), ("2026-01-05", 10, 10.5), ("2026-01-06", 10.5, 10.5)]
    market = {"AAA": [{"date": d, "open": o, "low": min(o, c), "close": c} for d, o, c in rows],
              "XBI": prices("XBI", [(d, 100, 100) for d, _, _ in rows])}
    filled = [t for t in pp.build(ledger, market)["agent"]["trades"] if t["status"] == "filled"]
    assert len(filled) == 1        # the 5% drift on day two is inside the band


def test_held_name_turning_wait_is_held_then_sold_after_grace():
    days = ["2026-01-0%d" % d for d in range(1, 10)]
    ledger = [{"date": days[0], "ticker": "AAA", "action": "buy", "positionPct": 0.10, "limitPrice": 100}]
    ledger += [{"date": d, "ticker": "AAA", "action": "wait", "positionPct": 0, "limitPrice": 100} for d in days[1:]]
    snaps = pp.target_snapshots(ledger)
    assert [snaps[d]["targets"]["AAA"] for d in days] == [0.10] * (1 + pp.WAIT_GRACE) + [0.0] * (8 - pp.WAIT_GRACE)
    assert snaps[days[1]]["hold"] == ["AAA"]
    never_held = pp.target_snapshots([{"date": days[0], "ticker": "BBB", "action": "wait", "positionPct": 0, "limitPrice": 1}])
    assert never_held[days[0]]["targets"]["BBB"] == 0.0
