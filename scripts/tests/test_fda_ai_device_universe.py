import fda_ai_device_universe as fu


def test_norm_and_matching_rules():
    assert fu.norm("ClearPoint Neuro, Inc.") == fu.norm("CLEARPOINT NEURO INC")
    sec = {"1": {"ticker": "IRTC", "title": "iRhythm Holdings, Inc.", "cik_str": 1},
           "2": {"ticker": "SGHT", "title": "Sight Sciences, Inc.", "cik_str": 2},
           "3": {"ticker": "CLPT", "title": "ClearPoint Neuro, Inc.", "cik_str": 3}}
    devices = [{"manufacturer": "iRhythm Technologies, Inc.", "decisionDate": "05/29/2026", "device": "ZEUS"},
               {"manufacturer": "Sight Diagnostics Ltd.", "decisionDate": "11/01/2019", "device": "OLO"},
               {"manufacturer": "ClearPoint Neuro Inc.", "decisionDate": "01/24/2025", "device": "ClearPoint"}]
    rows = {r["ticker"]: r for r in fu.match(fu.sponsors(devices), sec)}
    assert rows["CLPT"]["match"] == "全名" and rows["IRTC"]["match"].startswith("近似")
    assert "SGHT" not in rows                                   # 'diagnostics' vs 'sciences': a different firm
    assert rows["IRTC"]["latest"] == "2026-05-29" and rows["CLPT"]["cik"] == 3


def test_health_check_drops_non_health_approximate_matches():
    rows = [{"ticker": "ZBRA", "match": "近似（首词），需人工确认"}, {"ticker": "IRTC", "match": "近似（首词），需人工确认"},
            {"ticker": "CLPT", "match": "全名"}]
    sec = {"1": {"ticker": "ZBRA", "cik_str": 1}, "2": {"ticker": "IRTC", "cik_str": 2}}
    sic = {1: "3577", 2: "3845"}
    fu.health_check(rows, sec, "agent", fetch=lambda url, agent: {"sic": sic[int(url.split("CIK")[1][:10])]})
    assert [r.get("drop") for r in rows] == [True, False, None]
