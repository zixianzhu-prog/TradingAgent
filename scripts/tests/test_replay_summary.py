import json

import pytest
import replay_summary
from replay_case import CASE_SPECS, planned_case_status


def test_planned_cases_include_three_trends_and_two_false_alarms_without_fake_results():
    kinds = [row["kind"] for row in CASE_SPECS.values()]
    assert kinds.count("trend") == 3
    assert kinds.count("false_alarm") == 2
    row = planned_case_status("mrna-vaccines-2020")
    assert row["dataStatus"] == "missing-historical-data"
    assert row["detection"] is None and row["basket"] is None


def test_summary_calculates_excess_and_keeps_market_reaction_unknown(tmp_path):
    payload = {"case": "hit", "dailySignals": [{"date": "2020-01-01", "signals": []}],
               "detection": {"topic": "x", "confirmed": "2020-01-02"},
               "mapping": {"candidates": [{"ticker": "AAA"}]}, "pricing": {"asOf": "2020-01-02"},
               "basket": {"30": {"n": 1, "mean": 0.20, "benchmark": 0.05}}}
    row = replay_summary.summarise_payload(payload)
    assert row["horizons"]["30"]["excessReturn"] == pytest.approx(0.15)
    assert row["marketReactionDate"] is None
    assert row["pricingCheckedAsOf"] == "2020-01-02"


def test_build_lists_missing_planned_cases_and_silent_real_case(tmp_path):
    (tmp_path / "quiet.json").write_text(json.dumps({"case": "quiet", "dailySignals": [{"date": "d", "signals": []}],
                                                      "detection": None}), encoding="utf-8")
    result = replay_summary.build(tmp_path)
    assert result["counts"]["silent"] == 1
    assert result["counts"]["plannedMissing"] == 5
    assert result["completedOrSilent"][0]["verdict"] == "no-confirmed-signal"
