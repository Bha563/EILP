import streamlit as st
import re
from crew import explainer_crew
import crewai.llms.cache as _crewai_cache
import base64

def get_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

bg_image = get_base64("bg.png")
_crewai_cache.mark_cache_breakpoint = lambda msg: msg

st.set_page_config(page_title="EILP - Explain It Like a Professor", page_icon="🎓", layout="centered")

st.markdown(f"""
<style>
    .stApp {{
        background: linear-gradient(rgba(0,0,0,0.85), rgba(0,0,0,0.85)), url("data:image/png;base64,{bg_image}");
        background-size: cover;
        background-position: center bottom;
        background-attachment: fixed;
    }}
    h1 {{
        background: linear-gradient(90deg, #00c9a7, #22d3ee);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
    }}
    .stButton button {{
        background: linear-gradient(90deg, #00c9a7, #22d3ee);
        color: #0a1a1a;
        border: none;
        border-radius: 10px;
        padding: 0.5em 1.5em;
        font-weight: 700;
    }}
    .stTextInput input {{
        border-radius: 10px;
        border: 1px solid #00c9a7;
    }}
    section[data-testid="stSidebar"] {{
        background-color: #0a1f1a;
    }}
    .output-glass {{
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid rgba(255, 255, 255, 0.15);
        margin-top: 1rem;
    }}
</style>
""", unsafe_allow_html=True)

# Session state to store history
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar
with st.sidebar:
    st.header("📚 History")
    if st.session_state.history:
        for past_topic in reversed(st.session_state.history):
            st.write(f"• {past_topic}")
    else:
        st.write("No topics explained yet")

st.title("🎓 EILP")
st.caption("Explain It Like a Professor — formal, viva-ready explanations for any topic")

topic = st.text_input("Enter a topic:", placeholder="e.g. binary search, OOP, gradient descent")

if st.button("✨ Explain") and topic:
    with st.spinner("Thinking like a professor... this takes a moment 🎓"):
        result = explainer_crew.kickoff(inputs={"topic": topic})
    st.session_state.history.append(topic)

    explanation = str(result.tasks_output[2])  # Formal Explainer's output
    questions_raw = str(result.tasks_output[3])  # Gap Checker's output
    questions = re.split(r'(?<=\?)\s+', questions_raw)

    st.subheader("📘 Explanation")
    output_html = f"<div class='output-glass'>{explanation}</div>"
    st.markdown(output_html, unsafe_allow_html=True)

    st.subheader("❓ Likely Follow-up Questions")
    q_html = "<div class='output-glass'>"
    for q in questions:
        if q.strip():
            q_html += f"<p>• {q.strip()}</p>"
    q_html += "</div>"
    st.markdown(q_html, unsafe_allow_html=True)