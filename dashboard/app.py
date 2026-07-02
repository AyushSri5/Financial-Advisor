import streamlit as st
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from dashboard.components.sidebar import render_sidebar
from dashboard.components.chat import render_chat
from dashboard.components.agent_activity import render_agent_activity
from dashboard.components.portfolio_view import render_portfolio_view
from dashboard.components.risk_dashboard import render_risk_dashboard

# Page Config
st.set_page_config(
    page_title="FinAdvisor AI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def load_css():
    css_path = Path(__file__).parent / "styles" / "custom.css"
    if css_path.exists():
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_result" not in st.session_state:
    st.session_state.current_result = None

# Cache Workflow
@st.cache_resource
def get_workflow():
    from src.graph.workflow import create_workflow
    return create_workflow()

# Layout
st.session_state.user_profile = render_sidebar()

st.title("FinAdvisor AI — Multi-Agent Financial Advisory")
st.markdown("*Powered by LangGraph • ReAct & Chain-of-Thought Reasoning*")
st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs(["💬 Advisory Chat", "🔍 Agent Activity", "📊 Portfolio", "⚠️ Risk Analysis"])

workflow = get_workflow()

with tab1:
    render_chat(workflow)
    
with tab2:
    render_agent_activity(st.session_state.current_result)
    
with tab3:
    render_portfolio_view(st.session_state.current_result)
    
with tab4:
    render_risk_dashboard(st.session_state.current_result)
