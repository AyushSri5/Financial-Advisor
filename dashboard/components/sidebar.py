import streamlit as st
import json

def render_sidebar() -> dict:
    st.sidebar.title("🏛️ FinAdvisor AI")
    st.sidebar.markdown("---")
    
    st.sidebar.header("Risk Profile")
    risk_tolerance = st.sidebar.selectbox("Risk Tolerance", ["Moderate", "Conservative", "Aggressive"], index=0)
    investment_horizon = st.sidebar.selectbox("Investment Horizon", ["Medium-term 2-7yr", "Short-term 0-2yr", "Long-term 7+yr"], index=0)
    
    st.sidebar.header("Investment Goals")
    investment_goals = st.sidebar.multiselect(
        "Select Goals", 
        ["Wealth Growth", "Retirement", "Income Generation", "Capital Preservation", "Education Fund", "Emergency Fund"],
        default=["Wealth Growth"]
    )
    
    st.sidebar.header("Portfolio")
    investable_amount = st.sidebar.number_input("Investable Amount ($)", value=100000, step=10000)
    
    holdings_str = st.sidebar.text_area(
        "Current Holdings (JSON)", 
        value='{\n  "AAPL": 0.2,\n  "MSFT": 0.15,\n  "GOOGL": 0.15,\n  "AMZN": 0.1,\n  "VTI": 0.4\n}'
    )
    
    try:
        existing_portfolio = json.loads(holdings_str)
        total_weight = sum(existing_portfolio.values())
        if abs(total_weight - 1.0) > 0.01:
            st.sidebar.warning(f"Weights sum to {total_weight:.2f}. Consider normalizing to 1.0")
    except Exception as e:
        st.sidebar.error("Invalid JSON format")
        existing_portfolio = {}
        
    st.sidebar.markdown("---")
    st.sidebar.caption("System Info")
    st.sidebar.caption("LLM: GPT-4o (configured)")
    st.sidebar.caption("Vector Store: ChromaDB")
    
    if st.sidebar.button("🌱 Seed Knowledge Base"):
        try:
            from src.storage.seed_data import seed_knowledge_base
            seed_knowledge_base()
            st.sidebar.success("Knowledge base seeded!")
        except Exception as e:
            st.sidebar.error(f"Error seeding: {e}")
            
    return {
        "risk_tolerance": risk_tolerance.lower(),
        "investment_horizon": investment_horizon.split()[0].lower(),
        "investment_goals": [g.lower().replace(" ", "_") for g in investment_goals],
        "existing_portfolio": existing_portfolio,
        "investable_amount": investable_amount
    }
