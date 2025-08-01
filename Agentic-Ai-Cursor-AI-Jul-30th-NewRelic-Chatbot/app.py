import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
from typing import List, Dict

from config import Config
from chatbot_engine import NewRelicChatbot
from newrelic_client import NewRelicClient

# Page configuration
st.set_page_config(
    page_title=Config.APP_TITLE,
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1f77b4, #ff7f0e);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .bot-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    .quick-action {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        cursor: pointer;
        transition: transform 0.2s;
    }
    .quick-action:hover {
        transform: translateY(-2px);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'chatbot' not in st.session_state:
    st.session_state.chatbot = NewRelicChatbot()
if 'nr_client' not in st.session_state:
    st.session_state.nr_client = NewRelicClient()

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🤖 New Relic Chatbot Assistant</h1>
        <p>Your AI-powered monitoring and troubleshooting companion</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 Quick Actions")
        
        # Quick action buttons
        quick_actions = st.session_state.chatbot.get_quick_actions()
        for action in quick_actions:
            if st.button(f"📊 {action['title']}", key=action['action']):
                handle_quick_action(action['action'])
        
        st.markdown("---")
        
        # Help topics
        st.header("📚 Help Topics")
        help_topics = st.session_state.chatbot.get_help_topics()
        for topic in help_topics:
            if st.button(f"❓ {topic['topic']}", key=f"help_{topic['topic']}"):
                handle_help_topic(topic)
        
        st.markdown("---")
        
        # Configuration
        st.header("⚙️ Configuration")
        if st.button("🔑 Check API Status"):
            check_api_status()
        
        # Time range selector
        st.subheader("⏰ Time Range")
        time_range = st.selectbox(
            "Select time range for metrics:",
            Config.METRIC_TIME_RANGES,
            index=2  # Default to 1 hour
        )
        st.session_state.time_range = time_range

    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Chat interface
        st.header("💬 Ask Your Question")
        
        # Chat input
        user_question = st.text_area(
            "Ask about New Relic metrics, troubleshooting, or monitoring:",
            height=100,
            placeholder="e.g., Why is there a spike in logging bytes? How do I troubleshoot APM performance issues?"
        )
        
        col1_1, col1_2 = st.columns([1, 1])
        with col1_1:
            if st.button("🚀 Send Question", type="primary"):
                if user_question.strip():
                    process_user_question(user_question)
        
        with col1_2:
            if st.button("🔄 Clear Chat"):
                st.session_state.chat_history = []
                st.rerun()
        
        # Display chat history
        display_chat_history()
    
    with col2:
        # Metrics dashboard
        st.header("📊 Live Metrics")
        display_live_metrics()

def handle_quick_action(action: str):
    """Handle quick action button clicks"""
    questions = {
        "analyze_logging_spike": "Why is there a spike in logging bytes?",
        "analyze_browser_spike": "Why is there a spike in browser event bytes?",
        "analyze_apm_issues": "How do I troubleshoot APM performance issues?",
        "analyze_infrastructure": "What should I check for infrastructure monitoring issues?"
    }
    
    if action in questions:
        process_user_question(questions[action])

def handle_help_topic(topic: Dict):
    """Handle help topic button clicks"""
    question = f"Tell me about {topic['topic']} in New Relic"
    process_user_question(question)

def check_api_status():
    """Check New Relic API connection status"""
    try:
        # Test API connection
        apps = st.session_state.nr_client.get_apm_applications()
        if apps:
            st.success("✅ New Relic API connection successful!")
            st.info(f"Found {len(apps)} APM applications")
        else:
            st.warning("⚠️ API connected but no applications found")
    except Exception as e:
        st.error(f"❌ API connection failed: {str(e)}")

def process_user_question(question: str):
    """Process user question and add to chat history"""
    # Add user question to chat history
    st.session_state.chat_history.append({
        "role": "user",
        "content": question,
        "timestamp": datetime.now()
    })
    
    # Get bot response
    with st.spinner("🤖 Analyzing your question..."):
        response = st.session_state.chatbot.process_question(question)
    
    # Add bot response to chat history
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": response,
        "timestamp": datetime.now()
    })
    
    st.rerun()

def display_chat_history():
    """Display chat history with styling"""
    if not st.session_state.chat_history:
        st.info("💡 Start by asking a question about New Relic monitoring!")
        return
    
    for message in st.session_state.chat_history:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>You:</strong><br>
                {message["content"]}
            </div>
            """, unsafe_allow_html=True)
        else:
            # Display bot response
            response = message["content"]
            
            st.markdown(f"""
            <div class="chat-message bot-message">
                <strong>🤖 Assistant:</strong><br>
                {response.get('response', 'No response available')}
            </div>
            """, unsafe_allow_html=True)
            
            # Display additional information if available
            if response.get('type') == 'metric_spike':
                display_metric_analysis(response)
            elif response.get('suggestions'):
                st.markdown("**💡 Suggestions:**")
                for suggestion in response['suggestions']:
                    st.markdown(f"- {suggestion}")

def display_metric_analysis(response: Dict):
    """Display metric analysis with charts and data"""
    if response.get('data'):
        st.subheader("📈 Metric Analysis")
        
        # Create sample chart (in real implementation, use actual data)
        if response.get('metric_type') == 'logging':
            display_logging_chart()
        elif response.get('metric_type') == 'browser':
            display_browser_chart()
        elif response.get('metric_type') == 'apm':
            display_apm_chart()

def display_logging_chart():
    """Display logging metrics chart"""
    # Sample data - in real implementation, use actual New Relic data
    dates = pd.date_range(start='2024-01-01', periods=24, freq='H')
    values = [100, 120, 150, 200, 180, 160, 140, 130, 110, 100, 95, 90,
              85, 80, 75, 70, 65, 60, 55, 50, 45, 40, 35, 30]
    
    fig = px.line(x=dates, y=values, title="Logging Bytes Over Time")
    fig.update_layout(xaxis_title="Time", yaxis_title="Bytes Ingested")
    st.plotly_chart(fig, use_container_width=True)

def display_browser_chart():
    """Display browser metrics chart"""
    dates = pd.date_range(start='2024-01-01', periods=24, freq='H')
    values = [50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160,
              170, 180, 190, 200, 210, 220, 230, 240, 250, 260, 270, 280]
    
    fig = px.line(x=dates, y=values, title="Browser Events Over Time")
    fig.update_layout(xaxis_title="Time", yaxis_title="Events Ingested")
    st.plotly_chart(fig, use_container_width=True)

def display_apm_chart():
    """Display APM metrics chart"""
    dates = pd.date_range(start='2024-01-01', periods=24, freq='H')
    response_times = [100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210,
                      220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330]
    
    fig = px.line(x=dates, y=response_times, title="APM Response Times")
    fig.update_layout(xaxis_title="Time", yaxis_title="Response Time (ms)")
    st.plotly_chart(fig, use_container_width=True)

def display_live_metrics():
    """Display live metrics dashboard"""
    try:
        # Get current metrics
        time_range = st.session_state.get('time_range', '1 hour')
        
        # Logging metrics
        with st.container():
            st.subheader("📝 Logging Metrics")
            logging_data = st.session_state.nr_client.get_logging_metrics(time_range)
            if 'error' not in logging_data:
                st.metric("Bytes Ingested", "1.2 GB", "↑ 15%")
            else:
                st.error("Unable to fetch logging metrics")
        
        # Browser metrics
        with st.container():
            st.subheader("🌐 Browser Metrics")
            browser_data = st.session_state.nr_client.get_browser_metrics(time_range)
            if 'error' not in browser_data:
                st.metric("Events Ingested", "45.2K", "↑ 8%")
            else:
                st.error("Unable to fetch browser metrics")
        
        # Infrastructure metrics
        with st.container():
            st.subheader("🖥️ Infrastructure")
            infra_data = st.session_state.nr_client.get_infrastructure_metrics(time_range)
            if 'error' not in infra_data:
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("CPU Usage", "65%", "↑ 5%")
                with col2:
                    st.metric("Memory Usage", "78%", "↑ 12%")
            else:
                st.error("Unable to fetch infrastructure metrics")
    
    except Exception as e:
        st.error(f"Error fetching metrics: {str(e)}")

if __name__ == "__main__":
    main() 