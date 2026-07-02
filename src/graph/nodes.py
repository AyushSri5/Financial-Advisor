"""
Graph node functions that wrap each agent and update the shared AdvisoryState.

Each node function calls its corresponding agent module and returns
a partial state update dict.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from src.graph.state import AdvisoryState, TraceStep, AgentMessage

logger = logging.getLogger("financial_advisory.nodes")


# ── Supervisor Node ─────────────────────────────────────────────────────────

def supervisor_node(state: AdvisoryState) -> dict[str, Any]:
    """
    Orchestrator node — analyses the query via Chain-of-Thought and
    produces routing guidance for the specialist agents.
    """
    from src.agents.supervisor import run_supervisor

    logger.info("▶ Supervisor node invoked")
    return run_supervisor(state)


# ── Specialist Nodes (invoked in parallel via Send) ─────────────────────────

def market_analyst_node(state: AdvisoryState) -> dict[str, Any]:
    """
    Market Analyst node — runs a ReAct loop to analyse market conditions.
    """
    from src.agents.market_analyst import run_market_analyst

    logger.info("▶ Market Analyst node invoked")
    try:
        return run_market_analyst(state)
    except Exception as exc:
        logger.error("Market Analyst failed: %s", exc, exc_info=True)
        return {
            "market_analysis": {
                "raw_analysis": f"Error: {exc}",
                "status": "error",
            },
            "agent_trace": [
                TraceStep(
                    agent="market_analyst",
                    step_type="error",
                    content=f"Agent failed with error: {exc}",
                )
            ],
            "agent_messages": [
                AgentMessage(
                    sender="market_analyst",
                    recipient="all",
                    content=f"Market analysis failed: {exc}",
                    msg_type="warning",
                )
            ],
        }


def portfolio_manager_node(state: AdvisoryState) -> dict[str, Any]:
    """
    Portfolio Manager node — runs a ReAct loop for portfolio optimisation.
    """
    from src.agents.portfolio_manager import run_portfolio_manager

    logger.info("▶ Portfolio Manager node invoked")
    try:
        return run_portfolio_manager(state)
    except Exception as exc:
        logger.error("Portfolio Manager failed: %s", exc, exc_info=True)
        return {
            "portfolio_recommendation": {
                "raw_analysis": f"Error: {exc}",
                "status": "error",
            },
            "agent_trace": [
                TraceStep(
                    agent="portfolio_manager",
                    step_type="error",
                    content=f"Agent failed with error: {exc}",
                )
            ],
            "agent_messages": [
                AgentMessage(
                    sender="portfolio_manager",
                    recipient="all",
                    content=f"Portfolio analysis failed: {exc}",
                    msg_type="warning",
                )
            ],
        }


def risk_assessor_node(state: AdvisoryState) -> dict[str, Any]:
    """
    Risk Assessor node — runs a ReAct loop for quantitative risk analysis.
    """
    from src.agents.risk_assessor import run_risk_assessor

    logger.info("▶ Risk Assessor node invoked")
    try:
        return run_risk_assessor(state)
    except Exception as exc:
        logger.error("Risk Assessor failed: %s", exc, exc_info=True)
        return {
            "risk_assessment": {
                "raw_analysis": f"Error: {exc}",
                "status": "error",
            },
            "agent_trace": [
                TraceStep(
                    agent="risk_assessor",
                    step_type="error",
                    content=f"Agent failed with error: {exc}",
                )
            ],
            "agent_messages": [
                AgentMessage(
                    sender="risk_assessor",
                    recipient="all",
                    content=f"Risk assessment failed: {exc}",
                    msg_type="warning",
                )
            ],
        }


# ── Synthesiser Node ────────────────────────────────────────────────────────

def synthesizer_node(state: AdvisoryState) -> dict[str, Any]:
    """
    Synthesis node — combines all agent outputs into a unified advisory
    report using Chain-of-Thought reasoning.
    """
    from src.agents.synthesizer import run_synthesizer

    logger.info("▶ Synthesizer node invoked")
    try:
        return run_synthesizer(state)
    except Exception as exc:
        logger.error("Synthesizer failed: %s", exc, exc_info=True)
        return {
            "final_report": (
                "⚠️ **Advisory Generation Error**\n\n"
                f"The synthesis agent encountered an error: {exc}\n\n"
                "Individual agent results may still be available in the "
                "Agent Activity tab."
            ),
            "agent_trace": [
                TraceStep(
                    agent="synthesizer",
                    step_type="error",
                    content=f"Synthesis failed: {exc}",
                )
            ],
        }
