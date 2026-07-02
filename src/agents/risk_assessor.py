import json
import logging
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage
from src.config import get_llm
from src.graph.state import AdvisoryState, AgentMessage, TraceStep
from src.prompts.risk_prompts import RISK_ASSESSOR_SYSTEM_PROMPT
from src.tools.risk_metrics import (
    calculate_var,
    calculate_max_drawdown,
    stress_test,
    calculate_beta,
    calculate_correlation_matrix
)
from src.tools.vector_search import search_financial_knowledge

logger = logging.getLogger("financial_advisory.agents.risk_assessor")


def run_risk_assessor(state: AdvisoryState) -> dict:
    llm = get_llm()
    tools = [
        calculate_var,
        calculate_max_drawdown,
        stress_test,
        calculate_beta,
        calculate_correlation_matrix,
        search_financial_knowledge
    ]

    messages = state.get('agent_messages', [])
    supervisor_guidance = [
        m['content'] for m in messages if m.get('sender') == 'supervisor'
    ]

    query = state.get('query', '')
    profile = state.get('user_profile', {})

    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=RISK_ASSESSOR_SYSTEM_PROMPT
    )

    input_msg = (
        f"User Query: {query}\n"
        f"User Profile: {json.dumps(profile)}\n"
        f"Guidance: {'; '.join(supervisor_guidance)}"
    )

    try:
        result = agent.invoke({"messages": [HumanMessage(content=input_msg)]})
        final_response = result['messages'][-1].content

        trace_steps = [
            TraceStep(
                agent='risk_assessor',
                step_type='conclusion',
                content=str(final_response)
            )
        ]
        out_msgs = [
            AgentMessage(
                sender='risk_assessor',
                recipient='all',
                content='Risk assessment complete.',
                msg_type='info'
            )
        ]

        return {
            'risk_assessment': {
                'raw_analysis': final_response,
                'status': 'success'
            },
            'agent_trace': trace_steps,
            'agent_messages': out_msgs,
        }
    except Exception as e:
        logger.error(f"Risk assessor failed: {e}")
        raise
