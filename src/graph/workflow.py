"""
Main LangGraph workflow assembly.

Builds a StateGraph that orchestrates the multi-agent advisory pipeline:

    START ─▶ supervisor ─▶ [market_analyst | portfolio_manager | risk_assessor]
                                          (parallel via Send)
                            ──────────────────▼──────────────────
                                         synthesizer ─▶ END

The Supervisor uses Chain-of-Thought reasoning to prepare context, then the
three specialist agents run **in parallel** via the LangGraph `Send` API.
Results fan-in to the Synthesizer which produces the final advisory report.
"""

from __future__ import annotations

import logging
from typing import Any, Literal

from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

from src.graph.state import AdvisoryState
from src.graph.nodes import (
    supervisor_node,
    market_analyst_node,
    portfolio_manager_node,
    risk_assessor_node,
    synthesizer_node,
)

logger = logging.getLogger("financial_advisory.workflow")


# ─── Parallel Dispatch (fan-out) ────────────────────────────────────────────

def dispatch_to_agents(state: AdvisoryState) -> list[Send]:
    """
    Called after the supervisor node.  Returns a list of ``Send`` objects
    that trigger **parallel** execution of the three specialist agents.

    Each ``Send`` receives a *copy* of the current state so agents start
    from the same snapshot (including supervisor guidance in agent_messages).
    """
    logger.info("⚡ Dispatching to 3 specialist agents in parallel")

    # Build the payload each agent will receive
    payload: dict[str, Any] = {
        "query": state.get("query", ""),
        "user_profile": state.get("user_profile", {}),
        "agent_messages": state.get("agent_messages", []),
        "agent_trace": state.get("agent_trace", []),
    }

    return [
        Send("market_analyst", payload),
        Send("portfolio_manager", payload),
        Send("risk_assessor", payload),
    ]


# ─── Graph Construction ────────────────────────────────────────────────────

def create_workflow() -> StateGraph:
    """
    Build and compile the multi-agent advisory workflow.

    Returns a compiled LangGraph ``CompiledGraph`` ready for ``.invoke()``
    or ``.astream_events()``.
    """
    builder = StateGraph(AdvisoryState)

    # ── Add nodes ───────────────────────────────────────────────────────
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("market_analyst", market_analyst_node)
    builder.add_node("portfolio_manager", portfolio_manager_node)
    builder.add_node("risk_assessor", risk_assessor_node)
    builder.add_node("synthesizer", synthesizer_node)

    # ── Edges ───────────────────────────────────────────────────────────
    # 1. Start → Supervisor
    builder.add_edge(START, "supervisor")

    # 2. Supervisor → parallel dispatch to 3 agents (via Send)
    builder.add_conditional_edges("supervisor", dispatch_to_agents)

    # 3. Each specialist agent → Synthesizer (fan-in)
    builder.add_edge("market_analyst", "synthesizer")
    builder.add_edge("portfolio_manager", "synthesizer")
    builder.add_edge("risk_assessor", "synthesizer")

    # 4. Synthesizer → End
    builder.add_edge("synthesizer", END)

    # ── Compile ─────────────────────────────────────────────────────────
    graph = builder.compile()
    logger.info("✅ Advisory workflow compiled successfully")

    return graph


# ─── Convenience runner ─────────────────────────────────────────────────────

def run_advisory(
    query: str,
    user_profile: dict | None = None,
) -> AdvisoryState:
    """
    One-shot helper: build the graph, invoke it, return the final state.

    Parameters
    ----------
    query : str
        The user's natural-language financial question.
    user_profile : dict, optional
        Investor profile (risk_tolerance, investment_horizon, etc.).

    Returns
    -------
    AdvisoryState
        The completed state with all agent outputs and the final report.
    """
    if user_profile is None:
        user_profile = {
            "risk_tolerance": "moderate",
            "investment_horizon": "medium",
            "investment_goals": ["wealth_growth"],
        }

    initial_state: dict[str, Any] = {
        "query": query,
        "user_profile": user_profile,
        "agent_messages": [],
        "agent_trace": [],
    }

    workflow = create_workflow()
    result = workflow.invoke(initial_state)
    return result
