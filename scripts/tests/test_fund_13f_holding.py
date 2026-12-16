import fund_13f_holding as fhh


def book(filed, total, **pos):
    return {"filed": filed, "total": total, "positions": {k: {"value": v, "issuer": k} for k, v in pos.items()}}


def test_holding_follows_position_until_it_leaves():
    stored = {"funds": {"F": {"cik": "1", "quarters": {
        "2020-03-31": book("2020-05-15", 1000, A=500),
        "2020-06-30": book("2020-08-14", 1000, A=500, B=100),     # B new, 10%
        "2020-09-30": book("2020-11-14", 1000, A=500, B=100),
        "2020-12-31": book("2021-02-14", 1000, A=500),            # B gone
        "2021-03-31": book("2021-05-15", 1000, A=500, C=3),       # C under 0.5%: not a new position
    }}}}
    eps = fhh.episodes(stored)
    b = [e for e in eps if e["key"] == "B"]
    assert len(b) == 1 and b[0]["status"] == "closed" and b[0]["quarters"] == 2
    assert b[0]["exitVisible"] == "2021-02-14" and b[0]["exitPeriod"] == "2020-12-31"
    assert b[0]["entryValueUsd"] == 100 * 1000   # thousands before the 2023 form change
    assert not [e for e in eps if e["key"] in ("A", "C")]   # A held from the first filing (not new); C too small


def test_unit_by_book_size():
    assert fhh.usd_factor(5_000_000) == 1000 and fhh.usd_factor(4_900_000_000) == 1


def test_returns_price_sale_at_exit_quarter_end():
    ep = {"ticker": "B", "status": "closed", "entryPeriod": "2020-06-30", "lastPeriod": "2020-06-30", "exitPeriod": "2020-09-30",
          "entryVisible": "2020-08-14", "exitVisible": "2020-11-14", "entryValueUsd": 1000}
    s = {"2020-06-30": 10.0, "2020-08-17": 11.0, "2020-09-30": 12.0, "2020-11-16": 15.0}
    x = {d: 100.0 for d in s}
    fhh.returns(ep, {"B": s, "XBI": x})
    assert ep["fundReturn"] == 0.2 and ep["fundReturnPrereg"] == 0.0 and ep["pnlUsd"] == 200
    assert round(ep["followerReturn"], 4) == round(15 / 11 - 1, 4)
