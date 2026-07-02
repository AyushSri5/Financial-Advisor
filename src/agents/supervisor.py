import json
import logging
from langchain_core.messages import HumanMessage, SystemMessage
from src.config import get_llm
from src.graph.state import AdvisoryState, AgentMessage, TraceStep
from src.prompts.supervisor_prompts import SUPERVISOR_SYSTEM_PROMPT

logger = logging.getLogger("financial_advisory.agents.supervisor")

def run_supervisor(state: AdvisoryState) -> dict:
    """
    Supervisor agent (Chain-of-Thought, no tools).
    Analyzes the query and produces a routing plan.
    """
    llm = get_llm()
    query = state.get('query', '')
    profile = state.get('user_profile', {})
    
    input_msg = f"User Query: {query}\nUser Profile: {json.dumps(profile)}"
    
    try:
        messages = [
            SystemMessage(content=SUPERVISOR_SYSTEM_PROMPT),
            HumanMessage(content=input_msg)
        ]
        
        response = llm.invoke(messages)
        content = response.content
        
        trace_steps = [
            TraceStep(agent='supervisor', step_type='thought', content='Analyzing query and delegating tasks.'),
            TraceStep(agent='supervisor', step_type='conclusion', content=content)
        ]
        
        agent_messages = [
            AgentMessage(sender='supervisor', recipient='all', content=content, msg_type='info')
        ]
        
        return {
            'agent_trace': trace_steps,
            'agent_messages': agent_messages
        }
    except Exception as e:
        logger.error(f"Supervisor failed: {e}")
        raise
