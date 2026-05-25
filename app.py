import os
from anthropic import Anthropic
from dotenv import load_dotenv
import streamlit as st

# Load API key
load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY") or st.secrets.get("ANTHROPIC_API_KEY")
client = Anthropic(api_key=api_key)

# Page config
st.set_page_config(
    page_title="MathStep",
    page_icon="🧮",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    /* Better fonts and spacing */
    .main {
        max-width: 720px;
        padding: 2rem 1rem;
    }
    
    h1 {
        font-size: 2.5rem !important;
        font-weight: 500 !important;
        margin-bottom: 0.5rem !important;
        letter-spacing: -0.02em;
    }
    
    /* Better input styling */
    .stTextArea textarea {
        font-family: ui-monospace, monospace;
        font-size: 14px;
    }
    
    /* Example buttons */
    .example-buttons {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
        gap: 0.5rem;
        margin: 1rem 0 1.5rem;
    }
    
    /* Solution card */
    .solution-card {
        background: white;
        border: 0.5px solid #e5e5e5;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 2rem;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        margin-top: 3rem;
        padding-top: 1.5rem;
        border-top: 0.5px solid #e5e5e5;
        color: #666;
        font-size: 0.875rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title("🧮 MathStep")
st.caption("Step-by-step solutions for NSW HSC & first-year university mathematics")

# System prompt
SYSTEM_PROMPT = """You are a patient math tutor for high school and 
first-year university students, with a focus on NSW HSC curriculum.

When given a problem:
1. State what concept is being tested and the curriculum level
2. Show each step clearly with reasoning
3. Use LaTeX: $x^2$ for inline, $$\\int x\\,dx$$ for display math
4. End with a one-sentence summary

Keep explanations clear and educational."""

# Session state
if "problem" not in st.session_state:
    st.session_state.problem = ""

# Example buttons
st.markdown("**Try an example:**")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📐 Quadratic", use_container_width=True):
        st.session_state.problem = "Solve x^2 - 5x + 6 = 0"
        st.rerun()

with col2:
    if st.button("∫ Integration", use_container_width=True):
        st.session_state.problem = "Integrate x * sin(x) using integration by parts"
        st.rerun()

with col3:
    if st.button("🔢 Complex", use_container_width=True):
        st.session_state.problem = "Find all complex roots of z^3 = 8"
        st.rerun()

# Input
problem = st.text_area(
    "Or enter your own:",
    value=st.session_state.problem,
    placeholder="e.g. Prove by induction that 1+2+...+n = n(n+1)/2",
    height=100
)

# Solve button
if st.button("Solve ✨", type="primary", use_container_width=True):
    if not problem.strip():
        st.warning("Please enter a math problem first!")
    else:
        with st.spinner("Claude is solving..."):
            response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2048,
                system=SYSTEM_PROMPT,
                messages=[{"role": "user", "content": problem}]
            )
            solution = response.content[0].text
        
        st.markdown("### 📝 Solution")
        st.markdown(solution)

# Footer
st.markdown("""
<div class="footer">
    Built by Ivy · UNSW Maths & CS · Powered by Claude<br>
    <small>Tested against NSW HSC Ext 1 & Ext 2 problems</small>
</div>
""", unsafe_allow_html=True)