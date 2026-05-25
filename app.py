import streamlit as st
import os
from dotenv import load_dotenv
from core.agent import run_agent_query

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Cogniscan | Advanced AI Research Agent",
    page_icon="�",
    layout="wide",
)

# Custom CSS for a professional high-end AI/ML research environment
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Roboto+Mono&display=swap');

    /* Main App Background */
    .stApp {
        background-color: #0F172A;
        color: #F8FAFC;
        font-family: 'Inter', sans-serif;
    }
    
    /* Technical Details - Monospace */
    .tech-detail {
        font-family: 'Roboto Mono', monospace;
    }
    
    /* Header Container - Glassmorphism */
    .header-container {
        background: rgba(30, 41, 59, 0.7);
        padding: 2rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 0 20px rgba(6, 182, 212, 0.05);
    }
    
    /* Title Styling with Cyber Cyan Glow */
    .main-title {
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        font-size: 3rem;
        color: #F8FAFC;
        text-shadow: 0 0 20px rgba(6, 182, 212, 0.15);
        margin: 0;
    }
    
    /* Subtitle */
    .subtitle {
        color: #94A3B8;
        font-size: 1.1rem;
        margin-top: 0.5rem;
    }

    /* Action Center / Dashboard Cards */
    .dashboard-card {
        background: rgba(30, 41, 59, 0.7);
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }

    /* Metric Boxes */
    .metric-box {
        background: rgba(30, 41, 59, 0.7);
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #0F172A;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Message Bubbles */
    .stChatMessage {
        background: rgba(30, 41, 59, 0.7) !important;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        margin-bottom: 1rem;
    }

    /* Research Logs Expander */
    .stExpander {
        background: rgba(15, 23, 42, 0.5) !important;
        border: 1px solid rgba(6, 182, 212, 0.2) !important;
        border-radius: 12px;
    }

    /* Primary Accent Button - Cyber Cyan with Glow */
    .stButton > button {
        background: linear-gradient(135deg, #06B6D4 0%, #0891B2 100%) !important;
        color: #0F172A !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.5rem 1rem !important;
        transition: all 0.3s !important;
        box-shadow: 0 0 15px rgba(6, 182, 212, 0.2) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 0 25px rgba(6, 182, 212, 0.4) !important;
        filter: brightness(1.1);
    }

    /* File Uploader Customization - Full Violet Theme */
    [data-testid="stFileUploader"] {
        background: rgba(168, 85, 247, 0.05);
        border-radius: 12px;
        padding: 0.3rem;
        border: 1px solid rgba(168, 85, 247, 0.2);
    }
    
    [data-testid="stFileUploader"] section {
        padding: 0 !important;
        background-color: transparent !important;
    }

    [data-testid="stFileUploader"] label {
        display: none;
    }

    /* Targeting the 'Browse files' button inside uploader */
    [data-testid="stFileUploader"] button {
        background: linear-gradient(135deg, #A855F7 0%, #7E22CE 100%) !important;
        color: white !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 10px !important;
        transition: all 0.3s !important;
        box-shadow: 0 0 15px rgba(168, 85, 247, 0.2) !important;
        width: 100% !important;
        height: 32px !important;
        font-size: 0.8rem !important;
    }

    /* Injecting "200MB" text into the button via pseudo-element */
    [data-testid="stFileUploader"] button::after {
        content: " (200MB)";
        font-size: 0.65rem;
        opacity: 0.9;
    }

    /* Hiding the default "Limit 200MB per file" text from Streamlit */
    [data-testid="stFileUploader"] small {
        display: none !important;
    }

    [data-testid="stFileUploader"] button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 0 20px rgba(168, 85, 247, 0.4) !important;
    }

    /* Success States - Emerald Green */
    .status-online {
        color: #10B981;
        font-weight: bold;
    }

    /* Accent - Electric Violet */
    .violet-accent {
        color: #A855F7;
        font-weight: 600;
    }

    /* Secondary Text */
    .secondary-text {
        color: #94A3B8;
    }

    /* Hide standard Streamlit header/footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Header Section with integrated Document Analysis
hero_col1, hero_col2 = st.columns([1.8, 1.2])

with hero_col1:
    st.markdown("""
    <div class="header-container" style="height: 100%; display: flex; align-items: center; margin-bottom: 0;">
        <div style="display: flex; align-items: center; gap: 20px;">
            <div style="background: #06B6D4; padding: 15px; border-radius: 12px; display: flex; align-items: center; justify-content: center; box-shadow: 0 0 20px rgba(6, 182, 212, 0.3);">
                <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#0F172A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><path d="m21 21-4.3-4.3"></path><path d="M11 8a3 3 0 0 0-3 3"></path></svg>
            </div>
            <div>
                <h1 class="main-title">Cogniscan</h1>
                <p class="subtitle">Agentic Multi-Tool Research Platform</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with hero_col2:
    st.markdown("""
    <div class="dashboard-card" style="height: 100%; border-color: rgba(168, 85, 247, 0.4); padding: 0.8rem; display: flex; flex-direction: column; gap: 4px; background: rgba(168, 85, 247, 0.05);">
        <div style="display: flex; align-items: center; gap: 8px;">
            <span style="font-size: 1rem;">📄</span>
            <h3 style="margin: 0; font-size: 0.9rem; color: #A855F7; font-family: 'Inter', sans-serif; font-weight: 600;">Document Analysis</h3>
        </div>
        <p class="secondary-text" style="font-size: 0.7rem; margin: 0; opacity: 0.8;">Ground research in your data.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Ultra-compact uploader position
    st.markdown('<div style="margin-top: -3.6rem; padding: 0 0.8rem;">', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"], label_visibility="collapsed")
    
    if uploaded_file:
        os.makedirs("data/temp_uploads", exist_ok=True)
        file_path = os.path.join("data/temp_uploads", uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        st.markdown(f'<p class="violet-accent" style="font-size: 0.65rem; margin-top: 0.1rem; text-align: center;">✓ {uploaded_file.name}</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Quick Actions / Stats Row
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class="metric-box">
        <p style="margin:0; font-size: 0.8rem; color: #94A3B8;">Status</p>
        <p class="status-online" style="margin:0;">● Online</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="metric-box">
        <p style="margin:0; font-size: 0.8rem; color: #94A3B8;">LLM Engine</p>
        <p class="tech-detail" style="margin:0; font-weight: bold; color: #F8FAFC;">Llama 3.3</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="metric-box">
        <p style="margin:0; font-size: 0.8rem; color: #94A3B8;">Tools</p>
        <p class="tech-detail" style="margin:0; font-weight: bold; color: #06B6D4;">6 Active</p>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class="metric-box">
        <p style="margin:0; font-size: 0.8rem; color: #94A3B8;">Memory</p>
        <p class="tech-detail" style="margin:0; font-weight: bold; color: #F8FAFC;">Enabled</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Main Dashboard Layout
main_col, side_col = st.columns([2, 1])

with side_col:
    st.markdown("""
    <div class="dashboard-card">
        <h3 style="margin-top: 0; font-size: 1.1rem; color: #F8FAFC;">🛠️ Toolbox Details</h3>
        <p class="secondary-text" style="font-size: 0.85rem; margin-bottom: 1rem;">Cogniscan is equipped with a high-precision suite of external research tools.</p>
        <div class="tech-detail" style="font-size: 0.85rem; color: #F8FAFC; line-height: 1.8;">
        - 🌐 <b>Web Search:</b> DDG Indexing<br>
        - 📄 <b>PDF Reader:</b> PyPDF Engine<br>
        - 🧮 <b>Calculator:</b> High-Precision<br>
        - 🗄️ <b>Database:</b> DuckDB SQL<br>
        - 📖 <b>Wikipedia:</b> Global Knowledge<br>
        - ✂️ <b>Scraper:</b> BeautifulSoup
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Session Reset in Sidebar instead of Main UI for cleaner look
    with st.sidebar:
        st.header("⚙️ Settings")
        if st.button("🗑️ Reset Session", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

with main_col:
    # Display chat messages in the main column
    chat_container = st.container()
    with chat_container:
        if not st.session_state.messages:
            st.markdown("""
            <div style="text-align: center; padding: 2rem 2rem 1rem 2rem;">
                <p style="font-size: 1.5rem; color: #F8FAFC; font-weight: 600;">Ready to begin your research?</p>
                <p class="secondary-text" style="margin-bottom: 2rem;">Ask about fusion energy, Bitcoin performance, or local database researchers.</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Integrated chat input for the "Ready" state
            initial_query = st.text_input("Start your research hunt...", key="initial_query", placeholder="e.g. Find top AI breakthroughs in 2024")
            if st.button("🚀 Begin Analysis", use_container_width=True):
                if initial_query:
                    st.session_state.messages.append({"role": "user", "content": initial_query})
                    st.rerun()
            
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                if "logs" in message and message["logs"]:
                    with st.expander("🕵️ Research Trace"):
                        for step, observation in message["logs"]:
                            st.info(f"**Action:** {step.tool} | **Input:** {step.tool_input}")
                            st.success(f"**Observation:** {observation[:300]}...")

# Persistent chat input only shown after first message
if st.session_state.messages:
    if query := st.chat_input("Continue your research..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": query})
        
        # Process with agent immediately
        with st.chat_message("assistant"):
            with st.spinner("Agent is hunting for answers..."):
                try:
                    # Format history for the agent
                    history = []
                    for i in range(0, len(st.session_state.messages) - 1, 2):
                        if i + 1 < len(st.session_state.messages):
                            history.append({
                                "user": st.session_state.messages[i]["content"],
                                "ai": st.session_state.messages[i+1]["content"]
                            })

                    # Check for uploaded PDF path
                    current_pdf_path = None
                    if uploaded_file:
                        current_pdf_path = os.path.join("data/temp_uploads", uploaded_file.name)

                    result = run_agent_query(query, history, current_pdf_path)
                    
                    if "error" in result:
                        st.error(f"Error: {result['error']}")
                    else:
                        answer = result["output"]
                        logs = result["logs"]
                        
                        st.markdown(answer)
                        
                        # Show logs in expander
                        if logs:
                            with st.expander("🕵️ Research Trace"):
                                for step, observation in logs:
                                    st.info(f"**Action:** {step.tool} | **Input:** {step.tool_input}")
                                    st.success(f"**Observation:** {observation[:300]}...")
                        
                        # Add assistant response to history
                        st.session_state.messages.append({
                            "role": "assistant", 
                            "content": answer, 
                            "logs": logs
                        })
                        st.rerun()
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
else:
    # Handle the initial query processing if it was just added
    if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
        query = st.session_state.messages[-1]["content"]
        with st.chat_message("assistant"):
            with st.spinner("Agent is hunting for answers..."):
                try:
                    # Check for uploaded PDF path
                    current_pdf_path = None
                    if uploaded_file:
                        current_pdf_path = os.path.join("data/temp_uploads", uploaded_file.name)

                    result = run_agent_query(query, [], current_pdf_path)
                    if "error" in result:
                        st.error(f"Error: {result['error']}")
                    else:
                        answer = result["output"]
                        logs = result["logs"]
                        st.markdown(answer)
                        if logs:
                            with st.expander("🕵️ Research Trace"):
                                for step, observation in logs:
                                    st.info(f"**Action:** {step.tool} | **Input:** {step.tool_input}")
                                    st.success(f"**Observation:** {observation[:300]}...")
                        st.session_state.messages.append({
                            "role": "assistant", 
                            "content": answer, 
                            "logs": logs
                        })
                        st.rerun()
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

# Footer
#st.markdown("---")
#st.markdown("<p style='text-align: center;'>Built with ❤️ using LangChain, Groq, and Streamlit</p>", unsafe_allow_html=True)
