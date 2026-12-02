import calibrate_multiples as cm
import peer_multiples as pm

SNAP = {"data_date": "January 2026", "industries": {"Healthcare Products": {"ps": 3.9, "firms": 200}}}


def _row(t, price, rev):
    return {"ticker": t, "price": price, "shares": 1e6, "quarterly_revenue_m": rev, "scenario_inputs": {"metric": "sales"}}


def test_own_comparables_replace_ai_peers():
    companies = [_row("CARL", 80, 1), _row("AAA", 40, 1), _row("BBB", 20, 1), _row("CCC", 60, 1)]
    own = {"asOf": "2026-12-02", "groups": {"CARL": {"why": "spine makers", "peers": {
        "GMED": {"ps": 3.12}, "SIBN": {"ps": 5.25}, "SYK": {"ps": 4.62}, "ZBH": {"ps": 2.34}, "ATEC": {"ps": 1.38}}}}}
    out = cm.calibrate(companies, SNAP, own)["companies"]["CARL"]
    assert out["base"] == 3.1 and out["bull"] == 4.6 and out["bear"] == 3.1 and out["ownPeers"]
    assert "GMED 3.1x" in out["basis"]["base"]
    # without the snapshot the AI-medicine peer median still applies
    assert cm.calibrate(companies, SNAP)["companies"]["CARL"].get("ownPeers") is None


def test_fewer_than_three_comparables_fall_back():
    companies = [_row("CARL", 80, 1), _row("AAA", 40, 1), _row("BBB", 20, 1)]
    own = {"groups": {"CARL": {"why": "x", "peers": {"GMED": {"ps": 3.1}, "SIBN": {"ps": 5.2}}}}}
    assert cm.calibrate(companies, SNAP, own)["companies"]["CARL"].get("ownPeers") is None


def test_build_uses_fetcher():
    payload = pm.build(lambda ts: {t: {"ps": 2.0} for t in ts})
    assert set(payload["groups"]["CARL"]["peers"]) == {"GMED", "SIBN", "SYK", "ZBH", "ATEC"}
