import fund_13f_history as h


def stored(quarters):
    return {"funds": {"Fund A": {"cik": "1", "quarters": quarters}}}


def q(filed, positions, total=100.0):
    return {"filed": filed, "accession": "0001-26-000001", "total": total,
            "positions": {k: {"value": v, "issuer": k, "cusip": k} for k, v in positions.items()}}


def test_new_position_needs_absence_last_quarter_and_half_percent_weight():
    data = stored({"2024-03-31": q("2024-05-15", {"OLD": 50.0}),
                   "2024-06-30": q("2024-08-14", {"OLD": 50.0, "NEW": 1.0, "TINY": 0.2})})
    events = h.initiations(data)
    assert [e["key"] for e in events] == ["NEW"]
    assert events[0]["visible"] == "2024-08-14"


def test_gap_between_filings_is_not_read_as_new_positions():
    data = stored({"2023-03-31": q("2023-05-15", {}), "2024-06-30": q("2024-08-14", {"NEW": 10.0})})
    assert h.initiations(data) == []


def test_clock_starts_after_the_filing_date():
    xbi = {f"2025-01-{d:02d}": 100.0 for d in range(1, 31)}
    stock = dict(xbi)
    stock["2025-01-10"] = 100.0  # the filing day itself is not the entry
    stock.update({d: 110.0 for d in xbi if d > "2025-01-10"})
    out = h.outcome(stock, xbi, "2025-01-10", 5)
    assert out["excess"] == 0.0  # entry is the first close after the filing, already 110


def test_immature_outcome_is_none():
    xbi = {f"2025-01-{d:02d}": 100.0 for d in range(1, 10)}
    assert h.outcome(xbi, xbi, "2025-01-05", 120) is None


def test_qualification_rule():
    assert h.qualifies(h.stats([0.1] * 20))
    assert not h.qualifies(h.stats([0.1] * 19))       # too few matured samples
    assert not h.qualifies(h.stats([-0.1] * 20))      # mean below XBI
    assert not h.qualifies(h.stats([1.0] * 9 + [-0.01] * 11))  # positive mean, but fewer than half beat XBI


def test_short_name_match_checks_the_remaining_words():
    short = {"turning point": ("TPB", "turning point brands"), "international business": ("IBM", "international business machines")}
    assert h.match("TURNING POINT THERAPEUTICS INC", {}, short) is None
    assert h.match("INTERNATIONAL BUSINESS MACHS", {}, short) == "IBM"


def test_consensus_starts_when_the_second_fund_is_public():
    events = [{"fund": "A", "key": "123456", "issuer": "X", "period": "2024-06-30", "visible": "2024-08-01", "url": "u"},
              {"fund": "B", "key": "123456", "issuer": "X", "period": "2024-06-30", "visible": "2024-08-14", "url": "u"},
              {"fund": "C", "key": "999999", "issuer": "Y", "period": "2024-06-30", "visible": "2024-08-02", "url": "u"}]
    out = h.consensus(events)
    assert len(out) == 1 and out[0]["visible"] == "2024-08-14" and out[0]["funds"] == 2


def test_book_keys_by_issuer_cusip_so_a_rename_is_not_new():
    rows = [{"issuer": "OLD NAME INC", "cusip": "123456101", "value": 5.0, "shares": 1, "putCall": None},
            {"issuer": "OLD NAME INC", "cusip": "123456101", "value": 1.0, "shares": 1, "putCall": "Call"}]
    positions, total = h.book(rows)
    assert list(positions) == ["123456"] and total == 5.0
