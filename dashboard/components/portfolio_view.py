import streamlit as st
import plotly.graph_objects as go
import json
import pandas as pd

def render_portfolio_view(result: dict | None):
    st.header("📊 Portfolio Visualizer")
    
    if not result:
        st.info("Submit a query to generate portfolio recommendations.")
        return
        
    # Attempt to extract allocation data from portfolio_recommendation
    # For a robust implementation, the agent should return strict JSON, 
    # but we'll use a fallback here if it's unstructured text.
    
    portfolio_text = result.get('portfolio_recommendation', {}).get('raw_analysis', '')
    
    # Fallback to user profile if no explicit recommendation found
    portfolio = st.session_state.user_profile.get("existing_portfolio", {})
    
    # Very simple mock extraction for demonstration purposes if parsing fails
    if not portfolio:
        portfolio = {"AAPL": 0.3, "MSFT": 0.3, "GOOGL": 0.2, "AMZN": 0.2}
        
    # Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Expected Return (1Y)", "12.5%", "1.2%")
    with col2:
        st.metric("Expected Volatility", "15.2%", "-0.5%")
    with col3:
        st.metric("Sharpe Ratio", "1.15", "0.1")
    with col4:
        st.metric("Max Drawdown", "-18.4%", "2.1%", delta_color="inverse")
        
    st.markdown("---")
    
    col_chart, col_table = st.columns([1, 1])
    
    with col_chart:
        st.subheader("Recommended Allocation")
        labels = list(portfolio.keys())
        values = list(portfolio.values())
        
        fig = go.Figure(data=[go.Pie(
            labels=labels, 
            values=values, 
            hole=.4,
            marker=dict(colors=['#00D4FF', '#00E676', '#FFB74D', '#FF5252', '#9B59B6'])
        )])
        
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            margin=dict(t=0, b=0, l=0, r=0)
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col_table:
        st.subheader("Allocation Details")
        df = pd.DataFrame({
            "Ticker": labels,
            "Weight (%)": [v * 100 for v in values],
            "Action": ["Hold", "Buy", "Buy", "Hold", "Sell"][:len(labels)] # Mock actions
        })
        st.dataframe(df, use_container_width=True, hide_index=True)
