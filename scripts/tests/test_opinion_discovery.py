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
