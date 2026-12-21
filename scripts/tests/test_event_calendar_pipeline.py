from datetime import date

import event_calendar as ec


def test_log_catalysts_appends_only_new_pipeline_events(tmp_path):
    path = tmp_path / "ledger.jsonl"
    ev = [{"ticker": "MRNA", "kind": "临床试验主要完成", "date": "2027-02-28", "pipeline": True, "source": "x"},
          {"ticker": "TEM", "kind": "财报", "date": "2027-02-20", "pipeline": False},
          {"ticker": "MRNA", "kind": "财报", "date": "2027-02-20", "pipeline": True}]
    assert ec.log_catalysts(ev, date(2026, 12, 21), path) == 1
    assert ec.log_catalysts(ev, date(2026, 12, 22), path) == 0
