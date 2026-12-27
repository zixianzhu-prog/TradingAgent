import gate_backtest_wide as w


def row(cik, t, n, sic="2834"):
    return {"cik": cik, "ticker": t, "name": t, "n": n, "sics": [sic]}


def test_rank_tiers_cap_and_exclusion():
    medical = {"1": row("1", "AAA", 3), "2": row("2", "BBB", 5), "3": row("3", "CCC", 2), "4": row("4", "DDD", 9, "7372"),
               "5": row("5", "EEE", 1)}
    owned = {"1": row("1", "AAA", 1), "2": row("2", "BBB", 1), "6": row("6", "FFF", 2), "7": row("7", "GGG", 1, "7372")}
    out = w.rank(medical, owned, existing={"2"}, cap=4)
    assert [(r["ticker"], r["tier"]) for r in out] == [("AAA", "A"), ("FFF", "B"), ("CCC", "C"), ("EEE", "C")]
    # DDD (software SIC, medical only) and GGG (software SIC) are not health companies; BBB is already in the snapshot


def test_todo_orders_by_rank_then_date():
    snaps = {"2020-03-31": {"companies": [{"ticker": "X", "rank": 2, "gates": {}}, {"ticker": "Y", "rank": 1, "gates": {"decision": "watch"}}]},
             "2019-03-31": {"companies": [{"ticker": "Z", "rank": 2, "gates": {}}, {"ticker": "W", "rank": 1, "gates": {}}]}}
    assert [(d, c["ticker"]) for d, c in w.todo(snaps)] == [("2019-03-31", "W"), ("2019-03-31", "Z"), ("2020-03-31", "X")]


def test_claims_are_exclusive_and_released(tmp_path, monkeypatch):
    monkeypatch.setattr(w, "WIDE_DIR", tmp_path)
    assert w.claim("2020-03-31", "AAA") is True
    assert w.claim("2020-03-31", "AAA") is False       # the other grader has it
    w.release("2020-03-31", "AAA")
    assert w.claim("2020-03-31", "AAA") is True
    assert w.claim("2020-03-31", "BBB", ttl=0) is True
    assert w.claim("2020-03-31", "BBB", ttl=0) is True  # a stale claim can be taken over


def test_save_under_lock_keeps_other_rows(tmp_path, monkeypatch):
    import json
    monkeypatch.setattr(w, "WIDE_DIR", tmp_path)
    (tmp_path / "2020-03-31.json").write_text(json.dumps({"companies": [{"ticker": "A", "gates": {}}, {"ticker": "B", "gates": {}}]}))
    w.save("2020-03-31", "A", {"decision": "watch"})
    w.save("2020-03-31", "B", {"decision": "reject"})
    snap = json.loads((tmp_path / "2020-03-31.json").read_text())
    assert [c["gates"]["decision"] for c in snap["companies"]] == ["watch", "reject"]
    assert w.decided("2020-03-31", "A")
