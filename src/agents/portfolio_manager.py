import json
import logging
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage
from src.config import get_llm
from src.graph.state import AdvisoryState, AgentMessage, TraceStep
from src.prompts.portfolio_prompts import PORTFOLIO_MANAGER_SYSTEM_PROMPT
from src.tools.portfolio_calculator import calculate_portfolio_return, calculate_sharpe_ratio, optimize_allocation, calculate_portfolio_metrics
from src.tools.vector_search import search_financial_knowledge

logger = logging.getLogger("financial_advisory.agents.portfolio_manager")

def run_portfolio_manager(state: AdvisoryState) -> dict:
    llm = get_llm()
    tools = [calculate_portfolio_return, calculate_sharpe_ratio, optimize_allocation, calculate_portfolio_metrics, search_financial_knowledge]
    
    supervisor_guidance = [m['content'] for m in state.get('agent_messages', []) if m.get('sender') == 'supervisor']
    
    query = state.get('query', '')
    profile = state.get('user_profile', {})
    
    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=PORTFOLIO_MANAGER_SYSTEM_PROMPT
    )
    
    input_msg = f"User Query: {query}\nUser Profile: {json.dumps(profile)}\nGuidance: {'; '.join(supervisor_guidance)}"
    
    try:
        result = agent.invoke({"messages": [HumanMessage(content=input_msg)]})
        final_response = result['messages'][-1].content
        
        trace_steps = [
            TraceStep(agent='portfolio_manager', step_type='conclusion', content=final_response)
        ]
        messages = [
            AgentMessage(sender='portfolio_manager', recipient='all', content='Portfolio recommendation complete.', msg_type='info')
        ]
        
        return {
            'portfolio_recommendation': {'raw_analysis': final_response, 'status': 'success'},
            'agent_trace': trace_steps,
            'agent_messages': messages,
        }
    except Exception as e:
        logger.error(f"Portfolio manager failed: {e}")
        raise
