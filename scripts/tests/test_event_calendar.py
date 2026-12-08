from datetime import date

import event_calendar as ec


def test_future_mentions_keeps_dated_events_in_the_window():
    text = ("The FDA assigned a PDUFA target action date of February 14, 2027. "
            "We will present new data at the ASCO Annual Meeting on January 20, 2027. "
            "Topline results were reported on March 3, 2026. "
            "This release contains forward-looking statements about a PDUFA date of January 5, 2027.")
    found = ec.future_mentions(text, date(2026, 12, 7))
    assert [(e["kind"], e["date"]) for e in found] == [("FDA 审批截止日", "2027-02-14"), ("大会报告", "2027-01-20")]


def test_dates_outside_the_window_are_ignored():
    assert ec.future_mentions("Topline data expected on June 30, 2027.", date(2026, 12, 7)) == []
    assert ec.future_mentions("The meeting was held on May 1, 2027.", date(2026, 12, 7)) == []
