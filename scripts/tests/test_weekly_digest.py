import json
from datetime import date

import weekly_digest as wd


def test_digest_lists_changes_tickets_and_inputs(tmp_path, monkeypatch):
    (tmp_path / "state/daily-snapshots").mkdir(parents=True)
    snap = lambda rr, tk: {"researchReady": rr, "tickets": tk}
    (tmp_path / "state/daily-snapshots/2026-11-30.json").write_text(json.dumps(snap(["AAA"], {"AAA": {"action": "buy", "limit": 10}})))
    (tmp_path / "state/daily-snapshots/2026-12-07.json").write_text(json.dumps(snap(["AAA", "BBB"], {"AAA": {"action": "starter", "limit": 10}, "BBB": {"action": "wait", "limit": 5}})))
    (tmp_path / "state/order-tickets.json").write_text(json.dumps({"tickets": [{"ticker": "AAA", "action": "starter", "positionPct": 0.005, "price": 8.0, "limitPrice": 10.0}]}))
    monkeypatch.setattr(wd, "ROOT", tmp_path)
    text = wd.build(date(2026, 12, 7))
    assert "Became research-ready: BBB" in text and "AAA: paper buy -> paper starter" in text and "BBB: new ticket, wait" in text
    assert "AAA: paper starter 0.5%" in text and "Needs your input" in text and "**" not in text
