import json
import logging
from langchain_core.messages import HumanMessage, SystemMessage
from src.config import get_llm
from src.graph.state import AdvisoryState, AgentMessage, TraceStep
from src.prompts.synthesis_prompts import SYNTHESIS_SYSTEM_PROMPT
from src.tools.vector_search import store_analysis

logger = logging.getLogger("financial_advisory.agents.synthesizer")

def run_synthesizer(state: AdvisoryState) -> dict:
    llm = get_llm()
    
    query = state.get('query', '')
    profile = state.get('user_profile', {})
    
    market_analysis = state.get('market_analysis', {}).get('raw_analysis', 'No market analysis available.')
    portfolio_recommendation = state.get('portfolio_recommendation', {}).get('raw_analysis', 'No portfolio recommendation available.')
    risk_assessment = state.get('risk_assessment', {}).get('raw_analysis', 'No risk assessment available.')
    
    input_msg = f"""User Query: {query}
User Profile: {json.dumps(profile)}

--- Market Analysis ---
{market_analysis}

--- Portfolio Recommendation ---
{portfolio_recommendation}

--- Risk Assessment ---
{risk_assessment}
"""
    
    try:
        messages = [
            SystemMessage(content=SYNTHESIS_SYSTEM_PROMPT),
            HumanMessage(content=input_msg)
        ]
        
        response = llm.invoke(messages)
        final_report = response.content
        
        trace_steps = [
            TraceStep(agent='synthesizer', step_type='thought', content='Synthesizing all agent outputs into final report.'),
            TraceStep(agent='synthesizer', step_type='conclusion', content='Final report generated successfully.')
        ]
        
        # Store in ChromaDB for future reference
        # Note: In a real app we might want this to be async or run in the background
        try:
            store_analysis.invoke({"content": final_report, "analysis_type": "portfolio"})
        except Exception as e:
            logger.warning(f"Failed to store final report in vector database: {e}")
            
        return {
            'final_report': final_report,
            'agent_trace': trace_steps
        }
    except Exception as e:
        logger.error(f"Synthesizer failed: {e}")
        raise
