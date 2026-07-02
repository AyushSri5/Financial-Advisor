"""
Financial Advisory System — CLI entry point.

Usage
-----
    python main.py                          # interactive mode
    python main.py "Analyse AAPL stock"     # single query
    python main.py --seed                   # seed the knowledge base
"""

from __future__ import annotations

import sys
import json
import logging

logger = logging.getLogger("financial_advisory.main")


def print_banner() -> None:
    banner = r"""
  ╔══════════════════════════════════════════════════════════════╗
  ║   🏛️  FinAdvisor AI — Multi-Agent Financial Advisory System  ║
  ║   Powered by LangGraph • ReAct & Chain-of-Thought Reasoning ║
  ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def run_interactive() -> None:
    """Run the advisory system in interactive REPL mode."""
    from src.graph.workflow import run_advisory

    print_banner()
    print("Type your financial question (or 'quit' to exit):\n")

    default_profile = {
        "risk_tolerance": "moderate",
        "investment_horizon": "medium",
        "investment_goals": ["wealth_growth"],
        "existing_portfolio": {
            "AAPL": 0.20,
            "GOOGL": 0.15,
            "MSFT": 0.15,
            "AMZN": 0.10,
            "BND": 0.20,
            "VTI": 0.20,
        },
        "investable_amount": 100_000,
    }

    while True:
        try:
            query = input("\n💬 You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n👋 Goodbye!")
            break

        if not query or query.lower() in ("quit", "exit", "q"):
            print("👋 Goodbye!")
            break

        print("\n🤖 Agents are analysing your query …\n")

        try:
            result = run_advisory(query, user_profile=default_profile)

            # Print final report
            report = result.get("final_report", "No report generated.")
            print("=" * 70)
            print("📋 ADVISORY REPORT")
            print("=" * 70)
            print(report)
            print("=" * 70)

            # Print agent trace summary
            traces = result.get("agent_trace", [])
            if traces:
                print(f"\n📊 Agent Activity: {len(traces)} reasoning steps recorded")
                for t in traces:
                    icon = {
                        "thought": "💭",
                        "action": "🔧",
                        "observation": "👁️",
                        "conclusion": "✅",
                        "error": "❌",
                    }.get(t.get("step_type", ""), "•")
                    print(f"  {icon} [{t.get('agent', '?')}] {t.get('content', '')[:120]}")

        except Exception as exc:
            logger.error("Advisory failed: %s", exc, exc_info=True)
            print(f"\n❌ Error: {exc}")


def seed_knowledge_base() -> None:
    """Seed ChromaDB with foundational financial knowledge."""
    from src.storage.seed_data import seed_knowledge_base as _seed
    print("🌱 Seeding financial knowledge base …")
    _seed()
    print("✅ Knowledge base seeded successfully!")


def main() -> None:
    """CLI entry point."""
    args = sys.argv[1:]

    if "--seed" in args:
        seed_knowledge_base()
        return

    if args and not args[0].startswith("-"):
        # Single query mode
        query = " ".join(args)
        from src.graph.workflow import run_advisory

        print_banner()
        print(f"💬 Query: {query}\n")
        print("🤖 Agents are analysing your query …\n")

        result = run_advisory(query)
        report = result.get("final_report", "No report generated.")
        print("=" * 70)
        print("📋 ADVISORY REPORT")
        print("=" * 70)
        print(report)
        print("=" * 70)
        return

    # Default: interactive mode
    run_interactive()


if __name__ == "__main__":
    main()
