import streamlit as st

def render_agent_activity(result: dict | None):
    st.header("🔍 Agent Activity Monitor")
    
    if not result:
        st.info("Agent activity will appear here once you submit a query.")
        
        # Placeholder Cards
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class="css-1r6slb0 e1tzin5v2">
                <h3><span class="badge badge-info">IDLE</span> 🎯 Supervisor</h3>
                <p>Waiting for query...</p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("""
            <div class="css-1r6slb0 e1tzin5v2">
                <h3><span class="badge badge-info">IDLE</span> 📊 Market Analyst</h3>
                <p>Waiting for task...</p>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class="css-1r6slb0 e1tzin5v2">
                <h3><span class="badge badge-info">IDLE</span> 💼 Portfolio Manager</h3>
                <p>Waiting for task...</p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("""
            <div class="css-1r6slb0 e1tzin5v2">
                <h3><span class="badge badge-info">IDLE</span> ⚠️ Risk Assessor</h3>
                <p>Waiting for task...</p>
            </div>
            """, unsafe_allow_html=True)
        return
        
    traces = result.get("agent_trace", [])
    
    # Filter traces by agent
    sup_traces = [t for t in traces if t.get('agent') == 'supervisor']
    ma_traces = [t for t in traces if t.get('agent') == 'market_analyst']
    pm_traces = [t for t in traces if t.get('agent') == 'portfolio_manager']
    ra_traces = [t for t in traces if t.get('agent') == 'risk_assessor']
    syn_traces = [t for t in traces if t.get('agent') == 'synthesizer']
    
    col1, col2 = st.columns(2)
    
    def render_agent_card(title, icon, agent_traces, status_class="success", status_text="COMPLETE"):
        html = f"""
        <div class="css-1r6slb0 e1tzin5v2" style="margin-bottom: 20px;">
            <h3><span class="badge badge-{status_class}">{status_text}</span> {icon} {title}</h3>
            <div style="max-height: 200px; overflow-y: auto; font-size: 0.9em; padding: 10px; background: rgba(0,0,0,0.2); border-radius: 5px;">
        """
        for t in agent_traces:
            step_icon = "💭" if t.get('step_type') == 'thought' else "✅"
            content = str(t.get('content', '')).replace('\n', '<br>')
            html += f"<p><strong>{step_icon} {t.get('step_type', 'Step').title()}:</strong> {content}</p>"
            
        if not agent_traces:
            html += "<p>No trace recorded.</p>"
            
        html += "</div></div>"
        return html
        
    with col1:
        st.markdown(render_agent_card("Supervisor", "🎯", sup_traces), unsafe_allow_html=True)
        st.markdown(render_agent_card("Market Analyst", "📊", ma_traces), unsafe_allow_html=True)
        st.markdown(render_agent_card("Synthesizer", "📝", syn_traces), unsafe_allow_html=True)
        
    with col2:
        st.markdown(render_agent_card("Portfolio Manager", "💼", pm_traces), unsafe_allow_html=True)
        st.markdown(render_agent_card("Risk Assessor", "⚠️", ra_traces), unsafe_allow_html=True)
        
    st.subheader("📡 Inter-Agent Communication Log")
    messages = result.get("agent_messages", [])
    
    if not messages:
        st.info("No inter-agent messages recorded.")
    else:
        for msg in messages:
            sender = msg.get('sender', 'unknown').replace('_', ' ').title()
            recipient = msg.get('recipient', 'all').title()
            content = msg.get('content', '')
            msg_type = msg.get('msg_type', 'info')
            
            badge_class = f"badge-{msg_type}" if msg_type in ['info', 'warning', 'success', 'danger'] else "badge-info"
            
            st.markdown(f"""
            <div style="padding: 10px; border-left: 4px solid var(--accent-blue); background: rgba(255,255,255,0.05); margin-bottom: 10px;">
                <span class="badge {badge_class}">{sender} &rarr; {recipient}</span>
                <p style="margin-top: 10px;">{content}</p>
            </div>
            """, unsafe_allow_html=True)
