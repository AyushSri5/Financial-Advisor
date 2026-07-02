import streamlit as st
import plotly.graph_objects as go

def render_risk_dashboard(result: dict | None):
    st.header("⚠️ Risk Analysis Dashboard")
    
    if not result:
        st.info("Submit a query to generate a risk assessment.")
        return
        
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Overall Risk Score")
        # Mock score for demonstration
        risk_score = 6.5
        
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = risk_score,
            domain = {'x': [0, 1], 'y': [0, 1]},
            gauge = {
                'axis': {'range': [1, 10]},
                'bar': {'color': "rgba(255,255,255,0.5)"},
                'steps': [
                    {'range': [1, 4], 'color': "rgba(0, 230, 118, 0.5)"},  # Green
                    {'range': [4, 7], 'color': "rgba(255, 183, 77, 0.5)"},  # Amber
                    {'range': [7, 10], 'color': "rgba(255, 82, 82, 0.5)"}   # Red
                ],
            }
        ))
        
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown(f"**Value at Risk (VaR 95% 1Y):** <span style='color:var(--accent-red); font-size:1.2em;'>-14.2%</span>", unsafe_allow_html=True)
        
    with col2:
        st.subheader("Stress Test Scenarios")
        
        scenarios = ['Market Crash (-30%)', 'Recession (-25%)', 'Rate Hike (-15%)', 'Tech Bubble (-40%)']
        impacts = [-22.5, -18.2, -12.1, -28.4] # Mock impacts
        
        fig2 = go.Figure(data=[
            go.Bar(
                x=scenarios, 
                y=impacts,
                marker_color=['#FF5252', '#FFB74D', '#FFB74D', '#FF5252']
            )
        ])
        
        fig2.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            yaxis_title="Projected Portfolio Impact (%)",
            height=300
        )
        st.plotly_chart(fig2, use_container_width=True)
        
    st.markdown("---")
    st.subheader("Key Risk Factors & Mitigation")
    
    st.markdown("""
    * <span class="badge badge-danger">High Tech Concentration</span> The portfolio is heavily weighted towards technology, increasing vulnerability to sector-specific shocks.
    * <span class="badge badge-warning">Interest Rate Sensitivity</span> Several holdings are highly sensitive to rising interest rates.
    """, unsafe_allow_html=True)
    
    with st.expander("Recommended Mitigation Strategies"):
        st.write("""
        1. **Diversify Sectors:** Reduce tech exposure by reallocating to defensive sectors like Healthcare or Consumer Staples.
        2. **Increase Fixed Income:** Consider adding short-duration bonds to lower overall portfolio volatility.
        3. **Implement Trailing Stops:** Protect downside risk on highly appreciated positions.
        """)
