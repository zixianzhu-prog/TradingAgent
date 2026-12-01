import portfolio_risk as risk
import pytest


def rows(closes, opens=None, volume=1000):
    opens = opens or closes
    return [{"date": f"2026-01-{i + 1:02d}", "open": opens[i], "close": close, "volume": volume}
            for i, close in enumerate(closes)]


def test_build_reports_correlation_drawdown_gaps_and_liquidity():
    tickets = {"portfolioUsd": 100_000, "tickets": [
        {"ticker": "AAA", "action": "buy", "positionPct": 0.01},
        {"ticker": "BBB", "action": "starter", "positionPct": 0.02},
        {"ticker": "WAIT", "action": "wait", "positionPct": 0},
    ]}
    prices = {
        "AAA": rows([100, 110, 99, 108, 97], [100, 100, 90, 110, 95], 10_000),
        "BBB": rows([50, 55, 49.5, 54, 48.5], [50, 50, 45, 55, 47], 20_000),
        "XBI": rows([100, 101, 100, 102, 101]),
        "IHI": rows([100, 101, 100, 102, 101]),
        "SPY": rows([100, 101, 100, 102, 101]),
    }
    companies = {"AAA": {"segment": "Diagnostics"}, "BBB": {"segment": "Diagnostics"}}
    result = risk.build(tickets, prices, companies)
    assert result["totalProposedWeight"] == 0.03
    assert result["correlations"]["highCorrelationPairs"][0]["correlation"] > 0.99
    assert result["risk"]["oneYear"]["maxDrawdown"] < 0
    assert result["risk"]["oneYear"]["var95OneDay"] > 0
    assert result["gaps"]["AAA"]["gap10PctCount"] >= 1
    assert result["liquidity"]["AAA"]["shareOfAverageDollarVolume"] < 0.01
    assert result["eventExposure"]["sharedCatalysts"]["CMS/reimbursement policy"] == ["AAA", "BBB"]


def test_cash_is_not_rescaled_to_full_investment():
    series = {"AAA": {"d1": 0.10, "d2": -0.10}}
    result = risk.portfolio_returns(series, {"AAA": 0.05})
    assert result["d1"] == pytest.approx(0.005)
    assert result["d2"] == pytest.approx(-0.005)
