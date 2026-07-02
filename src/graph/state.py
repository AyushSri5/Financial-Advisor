"""
Shared state definition for the LangGraph advisory workflow.

All agents read from and write to this TypedDict.  Keys annotated with
``Annotated[list, operator.add]`` use a *reducer* so that parallel agents
can safely append to the same list without data-loss.
"""

from __future__ import annotations

import operator
from typing import Annotated, Any, Optional, TypedDict


class UserProfile(TypedDict, total=False):
    """Investor profile supplied by the user via the dashboard sidebar."""
    risk_tolerance: str          # "conservative" | "moderate" | "aggressive"
    investment_horizon: str      # "short" | "medium" | "long"
    investment_goals: list[str]  # e.g. ["retirement", "wealth_growth"]
    existing_portfolio: dict[str, float]  # ticker -> weight
    investable_amount: float     # USD


class AgentMessage(TypedDict):
    """Structured message logged by an agent for inter-agent communication."""
    sender: str       # agent name
    recipient: str    # target agent name or "all"
    content: str      # message body
    msg_type: str     # "info" | "warning" | "recommendation" | "request"


class TraceStep(TypedDict):
    """Single reasoning step in an agent's execution trace."""
    agent: str
    step_type: str    # "thought" | "action" | "observation" | "conclusion"
    content: str


class AdvisoryState(TypedDict, total=False):
    """
    Central state flowing through the LangGraph advisory workflow.

    Mutable keys shared by parallel agents use the ``operator.add`` reducer
    so writes are merged automatically.
    """
    # ── Inputs ──────────────────────────────────────────────────────────
    query: str
    user_profile: UserProfile

    # ── Agent outputs (written by one agent each → no reducer needed) ──
    market_analysis: Optional[dict[str, Any]]
    portfolio_recommendation: Optional[dict[str, Any]]
    risk_assessment: Optional[dict[str, Any]]

    # ── Shared channels (written by multiple agents → reducer) ─────────
    agent_messages: Annotated[list[AgentMessage], operator.add]
    agent_trace: Annotated[list[TraceStep], operator.add]

    # ── Final output ───────────────────────────────────────────────────
    final_report: Optional[str]
