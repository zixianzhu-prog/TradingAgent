from datetime import date

import filing_alerts as fa


def test_classify_by_form_and_item():
    assert fa.classify("8-K", "5.02,9.01") == ("高管或董事变动", "高")
    assert fa.classify("8-K", "2.02,7.01,9.01") == ("季报/业绩、公开披露（Reg FD）", "看")
    assert fa.classify("NT 10-Q", "")[1] == "高"
    assert fa.classify("424B5", "")[0].startswith("发行说明书")
    assert fa.classify("144", "")[1] == "低"


def test_scan_reports_only_new_filings_and_flags_a_guidance_cut(monkeypatch):
    monkeypatch.setattr(fa, "load", lambda path, default: {"x": {"ticker": "AAA", "cik_str": 1}} if "tickers" in str(path) else default)
    monkeypatch.setattr(fa.time, "sleep", lambda s: None)
    feed = {"filings": {"recent": {"form": ["8-K", "8-K"], "accessionNumber": ["0001-26-2", "0001-26-1"],
                                   "filingDate": ["2026-12-08", "2026-12-01"], "items": ["2.02,9.01", "8.01"],
                                   "primaryDocument": ["a.htm", "b.htm"]}}}
    def fetch_json(url, agent):
        return feed if "submissions" in url else {"directory": {"item": [{"name": "ex99-1.htm"}]}}
    text = "Exhibit 99.1 The company now expects full year revenue guidance lowered to $10 to $12 million."
    state = {}
    first = fa.scan({"AAA": "模拟买入"}, state, "agent", date(2026, 12, 8), fetch_json, lambda url, agent: text)
    assert [a["accession"] for a in first] == ["0001-26-2"]           # first run: only the last 3 days
    assert first[0]["level"] == "高" and "下调" in first[0]["label"]
    assert fa.scan({"AAA": "模拟买入"}, state, "agent", date(2026, 12, 8), fetch_json, lambda url, agent: text) == []


def test_guidance_reads_the_6k_body_and_survives_a_bad_exhibit():
    def fetch_json(url, agent):
        return {"directory": {"item": [{"name": "exhibit99.htm"}, {"name": "report.htm"}]}}
    def fetch_text(url, agent):
        if url.endswith("exhibit99.htm"):
            raise OSError("boom")
        return "The company lowered its full-year revenue guidance to $10 to $12 million."
    g = fa.guidance(1, "0001", "agent", fetch_json, fetch_text, "report.htm")
    assert g["direction"] == "lowered" and g["url"].endswith("report.htm")


def test_top_fund_alert_is_medium_and_deduplicated():
    from datetime import date
    from filing_alerts import scan_fund_filings
    row = {"ticker": "ABC", "form": "SC 13D/A", "filed": "2026-12-17", "reportingPerson": "RA Capital Management", "accession": "123", "url": "https://sec.gov/a"}
    state = {}
    result = scan_fund_filings({"ABC": "research-ready"}, state, date(2026, 12, 17), [row])
    assert result[0]["level"] == "中" and result[0]["label"] == "顶级基金持股 5% 申报"
    assert not scan_fund_filings({"ABC": "research-ready"}, state, date(2026, 12, 17), [row])
