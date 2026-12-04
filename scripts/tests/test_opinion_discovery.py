from datetime import datetime, timezone

import opinion_discovery as od


CONFIG = {"publicOpinion": [{"id": "critic", "name": "A. Critic", "role": "clinical-skeptic"}]}
FILTER = {
    "deepReview": ["TEM", "RXRX"],
    "companies": {
        "TEM": {"company": "Tempus AI, Inc."},
        "RXRX": {"company": "Recursion Pharmaceuticals, Inc."},
    },
}


def article(title, url="https://example.com/a"):
    return {"title": title, "url": url, "content": "", "source": "Example", "published_at": "Fri, 27 Nov 2026 10:00:00 GMT"}


def test_discovery_maps_only_deep_review_companies_and_does_not_infer_stance():
    fetch = lambda query: [article("A. Critic questions Tempus AI clinical claims - Example")]
    payload = od.build(CONFIG, FILTER, {}, datetime(2026, 11, 28, tzinfo=timezone.utc), fetch)
    assert payload["summary"] == {"articlesScanned": 1, "candidates": 1, "newCandidates": 1,
                                   "pendingReview": 1, "unmappedArticles": 0}
    row = payload["candidates"][0]
    assert row["tickers"] == ["TEM"]
    assert row["reviewStatus"] == "needs-human-quote"
    assert "stance" not in row and "quote" not in row


def test_discovery_keeps_first_seen_time_and_manual_status():
    first = od.build(CONFIG, FILTER, {}, datetime(2026, 11, 28, tzinfo=timezone.utc),
                     lambda query: [article("A. Critic interviews Recursion Pharmaceuticals - Example")])
    first["candidates"][0]["reviewStatus"] = "dismissed-not-a-call"
    first["candidates"][0]["reviewNote"] = "Interview guest, not the commentator's view"
    second = od.build(CONFIG, FILTER, first, datetime(2026, 11, 29, tzinfo=timezone.utc),
                      lambda query: [article("A. Critic interviews Recursion Pharmaceuticals - Example")])
    row = second["candidates"][0]
    assert row["discoveredAt"].startswith("2026-11-28")
    assert row["reviewStatus"] == "dismissed-not-a-call"
    assert second["summary"]["newCandidates"] == 0


def test_unmapped_industry_commentary_is_not_queued_as_a_stock_call():
    payload = od.build(CONFIG, FILTER, {}, datetime(2026, 11, 28, tzinfo=timezone.utc),
                       lambda query: [article("A. Critic discusses biotech regulation - Example")])
    assert payload["candidates"] == []
    assert payload["summary"]["articlesScanned"] == 1
    assert payload["summary"]["unmappedArticles"] == 1
    assert payload["unmappedExamples"][0]["headline"].startswith("A. Critic discusses")


def test_cash_tags_sec_names_and_product_corroboration():
    companies = {"GH": {"company": "Guardant Health, Inc."}, "XYZ": {"company": "Example Holdings Inc."}}
    sec = {"0": {"ticker": "XYZ", "title": "Xylogenomics Corporation"}}
    watch = {"companies": [{"ticker": "GH", "products": ["Shield"]}]}
    universe = {"GH", "XYZ"}
    assert od.map_tickers("$GH reports results", companies, universe, sec, watch) == ["GH"]
    assert od.map_tickers("Xylogenomics reports results", companies, universe, sec, watch) == ["XYZ"]
    assert od.map_tickers("Shield study", companies, universe, sec, watch) == []
    assert od.map_tickers("Guardant Health presents Shield", companies, universe, sec, watch) == ["GH"]
    assert od.map_tickers("GH presents Shield", companies, universe, sec, watch) == ["GH"]
    assert od.map_tickers("a health example of a shield", companies, universe, sec, watch) == []


def test_unmapped_cash_tag_does_not_create_direction():
    payload = od.build(CONFIG, FILTER, {}, datetime(2026, 11, 28, tzinfo=timezone.utc),
                       lambda query: [article("$OTHER rises on positive news")])
    assert not payload["candidates"]
    assert payload["summary"]["unmappedArticles"] == 1
    assert "stance" not in payload["unmappedExamples"][0]
