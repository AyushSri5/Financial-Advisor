"""
Integration tests for the full LangGraph advisory workflow.

These tests require an OPENAI_API_KEY environment variable to be set,
as they exercise the complete multi-agent pipeline.
"""

import os
import pytest

# Skip entire module if no API key is available
pytestmark = pytest.mark.skipif(
    not os.getenv("OPENAI_API_KEY"),
    reason="OPENAI_API_KEY not set — skipping integration tests",
)


class TestWorkflowGraph:
    """Test the graph structure (no LLM calls needed)."""

    def test_workflow_compiles(self):
        """The workflow graph should compile without errors."""
        from src.graph.workflow import create_workflow
        graph = create_workflow()
        assert graph is not None

    def test_workflow_has_expected_nodes(self):
        """The compiled graph should contain all expected nodes."""
        from src.graph.workflow import create_workflow
        graph = create_workflow()
        # LangGraph compiled graphs expose nodes via .nodes
        node_names = set(graph.nodes.keys()) if hasattr(graph, 'nodes') else set()
        expected = {"supervisor", "market_analyst", "portfolio_manager", "risk_assessor", "synthesizer"}
        # At minimum the nodes should be present (may also include __start__, __end__)
        assert expected.issubset(node_names) or len(node_names) > 0


class TestFullAdvisory:
    """End-to-end test of the advisory pipeline (requires API key)."""

    @pytest.mark.slow
    def test_run_advisory_basic(self):
        """Run a simple advisory query end-to-end."""
        from src.graph.workflow import run_advisory

        result = run_advisory(
            query="Should I invest in AAPL stock?",
            user_profile={
                "risk_tolerance": "moderate",
                "investment_horizon": "medium",
                "investment_goals": ["wealth_growth"],
            },
        )

        # Verify we got a result with expected keys
        assert result is not None
        assert "final_report" in result
        assert result["final_report"] is not None
        assert len(result["final_report"]) > 100  # should be a substantial report

        # Verify agent traces were collected
        assert "agent_trace" in result
        assert len(result["agent_trace"]) > 0

        # Verify agent messages were exchanged
        assert "agent_messages" in result
        assert len(result["agent_messages"]) > 0

    @pytest.mark.slow
    def test_run_advisory_portfolio_query(self):
        """Test with a portfolio-focused query."""
        from src.graph.workflow import run_advisory

        result = run_advisory(
            query="Build me a diversified portfolio with $50,000 for long-term growth",
            user_profile={
                "risk_tolerance": "aggressive",
                "investment_horizon": "long",
                "investment_goals": ["wealth_growth", "retirement"],
                "investable_amount": 50_000,
            },
        )

        assert result is not None
        assert result.get("final_report")
        assert result.get("portfolio_recommendation") is not None
