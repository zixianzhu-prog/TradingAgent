from datetime import date, datetime, timedelta, timezone

import fund_vs_serenity as fvs


def series(start: float, daily: float, sessions: int = 90, first: date = date(2026, 1, 2)):
    out, price, day = {}, start, first
    while len(out) < sessions:
        if day.weekday() < 5:
            out[day.isoformat()] = price
            price *= 1 + daily
        day += timedelta(days=1)
    return out


def test_fund_directions_use_filed_information_only():
    assert fvs.fund_direction({"change": "new"}, "13f") == fvs.POSITIVE
    assert fvs.fund_direction({"change": "added"}, "13f") == fvs.POSITIVE
    assert fvs.fund_direction({"change": "trimmed"}, "13f") == fvs.NEGATIVE
    assert fvs.fund_direction({"change": "exited"}, "13f") == fvs.NEGATIVE
    assert fvs.fund_direction({"form": "SCHEDULE 13G", "initial": True}, "13d-g") == fvs.POSITIVE
    assert fvs.fund_direction({"form": "SCHEDULE 13G/A", "initial": False}, "13d-g") == fvs.NEUTRAL


def test_normalized_13f_uses_filed_not_period():
    opinion = {"fund13FSignals": [{"fund": "RA", "ticker": "AAA", "filed": "2026-02-16",
                                    "period": "2025-12-31", "change": "new", "shares": 10}], "fundSignals": []}
    row = fvs.normalize_signals(opinion)[0]
    assert row["visibleDate"] == "2026-02-16"
    assert row["period"] == "2025-12-31"


def test_serenity_lookup_never_uses_a_later_review():
    assessments = {"companies": [
        {"ticker": "AAA", "reviewed_at": "2026-01-05T10:00:00Z", "serenity_decision": "watch"},
        {"ticker": "AAA", "reviewed_at": "2026-01-10T10:00:00Z", "serenity_decision": "research-ready"},
    ]}
    assert fvs.assessment_at(assessments, "AAA", "2026-01-07")["serenity_decision"] == "watch"
    assert fvs.assessment_at(assessments, "AAA", "2026-01-04") is None


def test_build_scores_fund_serenity_and_fixed_random_at_same_horizon():
    opinion = {"fund13FSignals": [
        {"fund": "RA", "ticker": "AAA", "filed": "2026-01-02", "period": "2025-09-30", "change": "new", "shares": 10},
        {"fund": "RTW", "ticker": "BBB", "filed": "2026-01-02", "period": "2025-09-30", "change": "trimmed", "shares": 5},
    ], "fundSignals": []}
    assessments = {"companies": [
        {"ticker": "AAA", "reviewed_at": "2026-01-01T10:00:00Z", "serenity_decision": "research-ready"},
        {"ticker": "BBB", "reviewed_at": "2026-01-01T10:00:00Z", "serenity_decision": "reject"},
    ]}
    prices = {"AAA": series(100, 0.01), "BBB": series(100, -0.01), "XBI": series(100, 0)}
    payload = fvs.build(opinion, assessments, prices, datetime(2026, 4, 1, tzinfo=timezone.utc))
    row = payload["horizons"]["20"]
    assert row["groups"]["fund"]["samples"] == 2
    assert row["groups"]["fund"]["hitRate"] == 1
    assert row["groups"]["serenity"]["hitRate"] == 1
    assert row["groups"]["bothBullish"]["samples"] == 1
    assert row["groups"]["directionConflict"]["samples"] == 0
    assert row["groups"]["random"]["samples"] == 2
    assert row["verdict"] == "样本不足"


def test_waiting_and_sample_threshold_are_explicit():
    opinion = {"fund13FSignals": [{"fund": "RA", "ticker": "AAA", "filed": "2026-01-02",
                                    "period": "2025-09-30", "change": "new", "shares": 10}], "fundSignals": []}
    payload = fvs.build(opinion, {"companies": []}, {}, datetime(2026, 1, 3, tzinfo=timezone.utc))
    assert payload["observations"][0]["horizons"]["20"]["status"] == "waiting"
    assert payload["horizons"]["20"]["verdict"] == "样本不足"
    assert payload["horizons"]["20"]["minimumRequired"] == 30


def test_120_day_outcome_records_drawdown_and_factual_candidates_for_a_miss():
    opinion = {"fund13FSignals": [{"fund": "RA", "ticker": "AAA", "filed": "2026-01-02",
                                    "period": "2025-12-31", "change": "new", "shares": 10}], "fundSignals": []}
    assessments = {"companies": []}
    prices = {"AAA": series(100, -0.001, sessions=130), "XBI": series(100, 0, sessions=130)}
    events = {"AAA": [{"date": "2026-02-01", "title": "Filed event", "url": "https://example.test/e", "source": "SEC"}]}
    payload = fvs.build(opinion, assessments, prices, datetime(2026, 8, 1, tzinfo=timezone.utc), events)
    result = payload["observations"][0]["horizons"]["120"]["fund"]
    assert result["directionHit"] is False
    assert result["maxDrawdown"] < 0 and result["xbiMaxDrawdown"] == 0
    assert result["possibleReasons"][0]["title"] == "Filed event"
    assert payload["horizons"]["120"]["verdict"] == "样本不足"


def test_frozen_daily_ratings_are_read_from_the_ledger(tmp_path):
    import sqlite3
    import fund_vs_serenity as fvs
    db = tmp_path / "h.db"
    con = sqlite3.connect(db)
    con.execute("CREATE TABLE predictions (ticker TEXT, as_of TEXT, serenity_decision TEXT)")
    con.executemany("INSERT INTO predictions VALUES (?,?,?)", [("TEM", "2026-11-10", "research-ready"), ("TEM", "2026-11-20", "watch")])
    con.commit(); con.close()
    rows = fvs.frozen_ratings(db)
    picked = fvs.assessment_at({"companies": rows}, "TEM", "2026-11-16")
    assert picked["serenity_decision"] == "research-ready"   # the grade frozen before the signal, never a later one
    assert fvs.frozen_ratings(tmp_path / "missing.db") == []


def test_post_window_is_separate_and_counts_market_holidays():
    opinion = {"fund13FSignals": [{"fund": "F", "ticker": "AAA", "filed": "2026-11-16", "change": "new"}]}
    rows = [{"ticker": "AAA", "as_of": "2026-12-01", "serenity_decision": "research-ready"}]
    assert fvs.trading_days_after("2026-11-16", "2026-12-01") == 10
    payload = fvs.build(opinion, {"companies": rows}, {}, datetime(2026, 12, 2, tzinfo=timezone.utc))
    assert payload["observations"][0]["pairingType"] == "post10"
    assert payload["summary"]["withContemporaneousSerenity"] == 0
    assert payload["summary"]["withPost10Serenity"] == 1
    rows.append({"ticker": "AAA", "as_of": "2026-11-15", "serenity_decision": "watch"})
    assert fvs.matched_assessment(fvs.normalize_signals(opinion)[0], {"companies": rows}, {})[1] == "prior"
    assert fvs.matched_assessment(fvs.normalize_signals(opinion)[0], {"companies": rows[:1] + []}, {})[1] == "post10"
    rows[0]["as_of"] = "2026-12-02"
    assert fvs.matched_assessment(fvs.normalize_signals(opinion)[0], {"companies": rows[:1]}, {}) == (None, None)


def test_company_mapping_by_cik_and_sec_name():
    registry = {"0": {"ticker": "NEW", "cik_str": 123, "title": "Example Health Inc"}}
    assessments = {"companies": [{"ticker": "NEW", "as_of": "2026-11-10", "serenity_decision": "watch"}]}
    for identity in ({"ticker": "OLD", "cik": "000123"}, {"ticker": "OLD", "company": "Example Health Inc"}):
        signal = {**identity, "visibleDate": "2026-11-16"}
        assert fvs.matched_assessment(signal, assessments, registry)[1] == "prior"


def test_historical_regrade_is_a_separate_pairing_type():
    import fund_signal_regrade as fsr
    rows = fsr.as_assessments({"ABC|2026-02-17": {"decision": "research-ready"}, "XYZ|2026-02-17": {"decision": "not-ai-medicine"},
                               "QQQ|2026-02-17": {"decision": "incomplete"}})
    assert rows == [{"ticker": "ABC", "as_of": "2026-02-17", "serenity_decision": "research-ready", "source": "historical regrade"}]
    signal = {"ticker": "ABC", "visibleDate": "2026-02-17"}
    match, kind = fvs.matched_assessment(signal, {"companies": [], "regrades": rows}, {})
    assert kind == "regrade" and match["serenity_decision"] == "research-ready"
    # a regrade dated another day is not used
    assert fvs.matched_assessment({"ticker": "ABC", "visibleDate": "2026-03-01"}, {"companies": [], "regrades": rows}, {}) == (None, None)
