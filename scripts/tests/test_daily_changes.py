import daily_changes as dc


def test_compare_lists_every_kind_of_change():
    old = {"date": "2026-11-30", "researchReady": ["CBLL", "TEM"],
           "tickets": {"SDGR": {"action": "buy", "limit": 27.93}, "CAI": {"action": "starter", "limit": 33.12}},
           "gates": {"CBLL": {"supply_chain_map": {"status": "pass", "reason": "a"}}}}
    new = {"date": "2026-12-01", "researchReady": ["TEM", "GRAL"],
           "tickets": {"SDGR": {"action": "wait", "limit": 27.93}, "CAI": {"action": "starter", "limit": 29.0}},
           "gates": {"CBLL": {"supply_chain_map": {"status": "partial", "reason": "按 Serenity 规则：缺少上游"}}}}
    c = dc.compare(old, new)
    assert c["enteredResearchReady"] == ["GRAL"] and c["leftResearchReady"] == ["CBLL"]
    assert c["ticketActions"] == [{"ticker": "SDGR", "from": "buy", "to": "wait"}]
    assert c["limitMoves"][0]["ticker"] == "CAI" and c["gateFlips"][0]["to"] == "partial" and not c["quiet"]
    text = dc.render(c)
    assert "SDGR 下单动作：模拟买入 → 等待" in text and "CBLL 供应链门槛：pass → partial" in text


def test_identical_snapshots_are_quiet():
    s = {"date": "d", "researchReady": ["A"], "tickets": {"A": {"action": "buy", "limit": 10}}, "gates": {}}
    c = dc.compare(s, {**s, "date": "e"})
    assert c["quiet"] and "没有变化" in dc.render(c)
