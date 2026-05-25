import os
from anthropic import Anthropic
from dotenv import load_dotenv
import streamlit as st

# Load API key
load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# --- Page setup ---
st.set_page_config(
    page_title="MathStep",
    page_icon="🧮",
    layout="centered"
)

# --- Header ---
st.title("🧮 MathStep")
st.caption("Your AI math tutor — step-by-step solutions for NSW HSC & first-year uni")

# --- Math tutor prompt ---
SYSTEM_PROMPT = """You are a patient, expert math tutor specialising in 
the NSW HSC curriculum (Standard, Advanced, Extension 1, Extension 2) 
and first-year university mathematics.

When given a problem:
1. State which HSC topic and level it belongs to (e.g., "Extension 1 - Integration Techniques")
2. Identify the key concept being tested
3. Show each step clearly with reasoning
4. Use LaTeX wrapped in $ for inline math (e.g., $x^2$) and $$ for display math
5. End with a one-sentence summary of the method used

Be encouraging and clear. If the input is unclear or not math-related, 
politely ask for clarification or redirect to math topics."""

# --- Initialize session state for the input ---
if "problem" not in st.session_state:
    st.session_state.problem = ""

# --- Example problem buttons ---
st.markdown("**Try an example:**")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📐 Quadratic"):
        st.session_state.problem = "Solve x^2 - 5x + 6 = 0"
        st.rerun()

with col2:
    if st.button("∫ Integration"):
        st.session_state.problem = "Integrate x * sin(x) using integration by parts"
        st.rerun()

with col3:
    if st.button("🔢 Complex Roots"):
        st.session_state.problem = "Find all complex roots of z^3 = 8"
        st.rerun()
# --- Input box ---
problem = st.text_area(
    "Or enter your own math problem:",
    value=st.session_state.problem,
    placeholder="e.g. Prove by induction that 1+2+...+n = n(n+1)/2",
    height=100
)

# --- Solve button ---
if st.button("Solve ✨", type="primary"):
    if not problem.strip():
        st.warning("Please enter a math problem first!")
    else:
        with st.spinner("Claude is solving your problem..."):
            response = client.messages.create(
                model="claude-sonnet-4-5",
                max_tokens=2048,
                system=SYSTEM_PROMPT,
                messages=[
                    {"role": "user", "content": problem}
                ]
            )
            solution = response.content[0].text
        
        st.markdown("### 📝 Solution")
        st.markdown(solution)

# --- Footer ---
st.divider()
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "Built by Ivy · UNSW Maths & CS · Powered by Claude<br>"
    "<small>Tested against NSW HSC Ext 1 & Ext 2 problems</small>"
    "</div>",
    unsafe_allow_html=True
)