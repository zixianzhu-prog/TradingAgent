import ipo_watch as iw


def test_ai_quote_needs_the_company_own_ai_product():
    assert iw.ai_quote("We built a lab. Our proprietary AI platform predicts antibody binding from sequence alone.")
    assert iw.ai_quote("Our machine learning models read retinal images in under a minute.")
    assert iw.ai_quote("Revenue includes data from our AI diagnostic partners and major customers.") is None   # partners' AI
    assert iw.ai_quote("We rely on our AI providers and third-party AI models for parts of our software.") is None
    assert iw.ai_quote("We sell hearing aids through audiologists.") is None


def test_listing_hits_keep_health_filers_and_only_de_spac_8ks():
    hit = lambda form, sics, items=None: {"_source": {"form": form, "sics": sics, "items": items or []}}
    hits = [hit("S-1", ["2834"]), hit("8-K", ["2834"], ["7.01"]), hit("8-K", ["3841"], ["2.01"]), hit("S-1", ["4210"])]
    kept = iw.listing_hits(hits)
    assert [h["_source"]["form"] for h in kept] == ["S-1", "8-K"]
