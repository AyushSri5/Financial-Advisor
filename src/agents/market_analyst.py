import json
import logging
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage
from src.config import get_llm
from src.graph.state import AdvisoryState, AgentMessage, TraceStep
from src.prompts.market_prompts import MARKET_ANALYST_SYSTEM_PROMPT
from src.tools.market_data import get_stock_price, get_sector_performance, get_market_indices, get_historical_prices
from src.tools.news_sentiment import get_market_news, analyze_sentiment
from src.tools.vector_search import search_financial_knowledge

logger = logging.getLogger("financial_advisory.agents.market_analyst")

def run_market_analyst(state: AdvisoryState) -> dict:
    llm = get_llm()
    tools = [get_stock_price, get_sector_performance, get_market_indices, get_historical_prices, get_market_news, analyze_sentiment, search_financial_knowledge]
    
    supervisor_guidance = [m['content'] for m in state.get('agent_messages', []) if m.get('sender') == 'supervisor']
    
    query = state.get('query', '')
    profile = state.get('user_profile', {})
    
    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=MARKET_ANALYST_SYSTEM_PROMPT
    )
    
    input_msg = f"User Query: {query}\nUser Profile: {json.dumps(profile)}\nGuidance: {'; '.join(supervisor_guidance)}"
    
    try:
        result = agent.invoke({"messages": [HumanMessage(content=input_msg)]})
        final_response = result['messages'][-1].content
        
        trace_steps = [
            TraceStep(agent='market_analyst', step_type='conclusion', content=final_response)
        ]
        messages = [
            AgentMessage(sender='market_analyst', recipient='all', content='Market analysis complete.', msg_type='info')
        ]
        
        return {
            'market_analysis': {'raw_analysis': final_response, 'status': 'success'},
            'agent_trace': trace_steps,
            'agent_messages': messages,
        }
    except Exception as e:
        logger.error(f"Market analyst failed: {e}")
        raise
