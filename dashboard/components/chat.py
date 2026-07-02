import streamlit as st
import json

def render_chat(workflow):
    # Example queries
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Analyze AAPL stock for long-term investment", use_container_width=True):
            st.session_state.chat_input = "Analyze AAPL stock for long-term investment"
    with col2:
        if st.button("Build a diversified portfolio with $50K", use_container_width=True):
            st.session_state.chat_input = "Build a diversified portfolio with $50K"
    with col3:
        if st.button("What are the risks of heavy tech exposure?", use_container_width=True):
            st.session_state.chat_input = "What are the risks of heavy tech exposure?"
            
    # Display chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            
    # Chat input
    user_query = st.chat_input("Ask FinAdvisor AI...")
    
    # Handle pre-filled query from buttons
    if hasattr(st.session_state, 'chat_input') and st.session_state.chat_input:
        user_query = st.session_state.chat_input
        st.session_state.chat_input = None
        
    if user_query:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)
            
        with st.chat_message("assistant"):
            with st.spinner("🤖 Agents are analyzing your query..."):
                try:
                    initial_state = {
                        "query": user_query,
                        "user_profile": st.session_state.user_profile,
                        "agent_messages": [],
                        "agent_trace": []
                    }
                    
                    result = workflow.invoke(initial_state)
                    st.session_state.current_result = result
                    
                    final_report = result.get("final_report", "Error generating report.")
                    
                    st.markdown(final_report)
                    
                    # Expanders for detailed agent outputs
                    with st.expander("📊 Market Analysis Details"):
                        market = result.get('market_analysis', {}).get('raw_analysis', 'No data')
                        st.markdown(market)
                    
                    with st.expander("💼 Portfolio Recommendation Details"):
                        portfolio = result.get('portfolio_recommendation', {}).get('raw_analysis', 'No data')
                        st.markdown(portfolio)
                        
                    with st.expander("⚠️ Risk Assessment Details"):
                        risk = result.get('risk_assessment', {}).get('raw_analysis', 'No data')
                        st.markdown(risk)
                        
                    st.session_state.messages.append({"role": "assistant", "content": final_report})
                    
                except Exception as e:
                    error_msg = f"An error occurred during analysis: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})
