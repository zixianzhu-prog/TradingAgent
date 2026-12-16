from agent_matched_control import match_new_calls, profile_distance


def profile(ticker, cap, momentum, volatility=0.5):
    return {"ticker": ticker, "marketCapM": cap, "momentum60d": momentum,
            "annualizedVolatility": volatility}


def test_distance_prefers_same_stage_size_and_momentum():
    target = profile("A", 500, 0.10)
    close = profile("B", 520, 0.12)
    far = profile("C", 1500, -0.20)
    assert profile_distance(target, close, "growth", "growth") < profile_distance(target, far, "growth", "preparation")


def test_old_call_is_not_backfilled_with_newer_profile():
    blind = [{"frozenAt": "2026-01-01T10:00:00Z", "system": "serenity-agent",
              "calls": [{"ticker": "A", "action": "buy"}, {"ticker": "B", "action": "wait"}]}]
    market = {"generatedAt": "2026-01-02T00:00:00Z", "companies": [profile("A", 500, 0.1), profile("B", 510, 0.1)]}
    rows, skipped = match_new_calls(blind, market, {"generatedAt": "2026-01-01", "companies": []}, [])
    assert rows == []
    assert skipped[0]["reason"] == "market-profile-newer-than-call"


def test_forward_call_gets_one_deterministic_control():
    blind = [{"frozenAt": "2026-01-03T10:00:00Z", "system": "serenity-agent",
              "calls": [{"ticker": "A", "action": "starter"},
                        {"ticker": "B", "action": "wait"}, {"ticker": "C", "action": "avoid"}]}]
    market = {"generatedAt": "2026-01-03T09:00:00Z",
              "companies": [profile("A", 500, 0.1), profile("B", 510, 0.11), profile("C", 1500, -0.2)]}
    stages = {"generatedAt": "2026-01-02", "companies": [
        {"ticker": "A", "stage": "growth"}, {"ticker": "B", "stage": "growth"},
        {"ticker": "C", "stage": "preparation"}]}
    rows, skipped = match_new_calls(blind, market, stages, [])
    assert skipped == []
    assert rows[0]["targetTicker"] == "A"
    assert rows[0]["controlTicker"] == "B"
    assert rows[0]["status"] == "frozen-forward"


def test_incomplete_covariates_never_create_fake_match():
    assert profile_distance(profile("A", 500, 0.1), {"marketCapM": 500}, "growth", "growth") is None
