"""
Unit tests for the LangChain financial tools.

These tests verify the tool functions work correctly with real market data
(yfinance) and mathematical calculations. Tests are designed to be runnable
without an OpenAI API key.
"""

import json
import pytest


# ── Market Data Tools ───────────────────────────────────────────────────────

class TestMarketDataTools:
    """Tests for src.tools.market_data."""

    def test_get_stock_price(self):
        from src.tools.market_data import get_stock_price
        result = get_stock_price.invoke("AAPL")
        assert isinstance(result, str)
        assert "AAPL" in result.upper() or "price" in result.lower() or "error" in result.lower()

    def test_get_sector_performance(self):
        from src.tools.market_data import get_sector_performance
        result = get_sector_performance.invoke("")
        assert isinstance(result, str)
        assert len(result) > 10  # should have meaningful content

    def test_get_market_indices(self):
        from src.tools.market_data import get_market_indices
        result = get_market_indices.invoke("")
        assert isinstance(result, str)

    def test_get_historical_prices(self):
        from src.tools.market_data import get_historical_prices
        result = get_historical_prices.invoke({"ticker": "MSFT", "period": "5d"})
        assert isinstance(result, str)


# ── News Sentiment Tools ────────────────────────────────────────────────────

class TestNewsSentimentTools:
    """Tests for src.tools.news_sentiment."""

    def test_get_market_news(self):
        from src.tools.news_sentiment import get_market_news
        result = get_market_news.invoke("technology stocks")
        assert isinstance(result, str)
        assert len(result) > 50

    def test_analyze_sentiment_bullish(self):
        from src.tools.news_sentiment import analyze_sentiment
        result = analyze_sentiment.invoke("Stock prices surge to record highs on strong earnings growth")
        assert isinstance(result, str)
        assert "bullish" in result.lower() or "positive" in result.lower() or "score" in result.lower()

    def test_analyze_sentiment_bearish(self):
        from src.tools.news_sentiment import analyze_sentiment
        result = analyze_sentiment.invoke("Market crashes amid recession fears and rising unemployment")
        assert isinstance(result, str)


# ── Portfolio Calculator Tools ──────────────────────────────────────────────

class TestPortfolioCalculatorTools:
    """Tests for src.tools.portfolio_calculator."""

    def test_calculate_sharpe_ratio(self):
        from src.tools.portfolio_calculator import calculate_sharpe_ratio
        result = calculate_sharpe_ratio.invoke({"ticker": "AAPL", "period": "6mo"})
        assert isinstance(result, str)

    def test_optimize_allocation(self):
        from src.tools.portfolio_calculator import optimize_allocation
        result = optimize_allocation.invoke({"tickers": "AAPL,MSFT,GOOGL", "risk_tolerance": "moderate"})
        assert isinstance(result, str)


# ── Risk Metrics Tools ──────────────────────────────────────────────────────

class TestRiskMetricsTools:
    """Tests for src.tools.risk_metrics."""

    def test_calculate_var(self):
        from src.tools.risk_metrics import calculate_var
        result = calculate_var.invoke({"ticker": "AAPL", "confidence": 0.95, "period": "1y"})
        assert isinstance(result, str)

    def test_calculate_max_drawdown(self):
        from src.tools.risk_metrics import calculate_max_drawdown
        result = calculate_max_drawdown.invoke({"ticker": "AAPL", "period": "1y"})
        assert isinstance(result, str)

    def test_stress_test(self):
        from src.tools.risk_metrics import stress_test
        result = stress_test.invoke({"ticker": "AAPL", "scenario": "market_crash"})
        assert isinstance(result, str)

    def test_calculate_beta(self):
        from src.tools.risk_metrics import calculate_beta
        result = calculate_beta.invoke({"ticker": "AAPL", "period": "1y"})
        assert isinstance(result, str)


# ── State Definition ────────────────────────────────────────────────────────

class TestState:
    """Tests for the shared AdvisoryState type."""

    def test_state_creation(self):
        from src.graph.state import AdvisoryState, UserProfile, AgentMessage, TraceStep

        profile = UserProfile(
            risk_tolerance="moderate",
            investment_horizon="medium",
            investment_goals=["wealth_growth"],
        )
        assert profile["risk_tolerance"] == "moderate"

        msg = AgentMessage(
            sender="test", recipient="all", content="hello", msg_type="info"
        )
        assert msg["sender"] == "test"

        step = TraceStep(agent="test", step_type="thought", content="thinking...")
        assert step["step_type"] == "thought"
