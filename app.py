import streamlit as st
import time
import json

from src.rag_pipeline import RAGPipeline
from src.persona_detector import PersonaDetector
from src.response_generator import ResponseGenerator
from src.escalation import EscalationManager
from src.handoff import HandoffGenerator


# ---------------- PAGE CONFIG (Dark mode support) ----------------
st.set_page_config(
    page_title="AdsparkX AI Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- INIT MODELS ----------------
rag = RAGPipeline()
persona_detector = PersonaDetector()
response_generator = ResponseGenerator()
escalation_manager = EscalationManager()
handoff_generator = HandoffGenerator()

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []


# ---------------- CSS (ChatGPT-like UI + Dark mode polish) ----------------
st.markdown("""
<style>
.chat-container {
    max-width: 900px;
    margin: auto;
}

.user-msg {
    background-color: #DCF8C6;
    padding: 10px;
    border-radius: 10px;
    margin: 5px 0;
}

.ai-msg {
    background-color: #F1F0F0;
    padding: 10px;
    border-radius: 10px;
    margin: 5px 0;
}

/* Dark mode support */
@media (prefers-color-scheme: dark) {
    .ai-msg {
        background-color: #2b2b2b;
        color: white;
    }
    .user-msg {
        background-color: #005c4b;
        color: white;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- TITLE ----------------
st.title("🤖 AdsparkX ChatGPT-Style AI Support Agent")
st.caption("RAG + Persona Detection + Escalation + Enterprise AI UI")


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("⚙️ Controls")

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.session_state.history = []
        st.rerun()

    # ---------------- CHAT EXPORT FEATURE ----------------
    if st.button("📥 Download Chat"):
        chat_data = json.dumps(st.session_state.messages, indent=2)

        st.download_button(
            label="Download JSON",
            data=chat_data,
            file_name="chat_history.json",
            mime="application/json"
        )

    st.markdown("---")
    st.write("✔ RAG Enabled")
    st.write("✔ Persona Detection")
    st.write("✔ Escalation System")


# ---------------- DISPLAY CHAT HISTORY ----------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "assistant":
            st.markdown(msg["content"], unsafe_allow_html=True)
        else:
            st.write(msg["content"])


# ---------------- INPUT ----------------
user_input = st.chat_input("Type your message...")

if user_input:

    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.session_state.history.append(f"User: {user_input}")

    with st.chat_message("user"):
        st.write(user_input)

    # ---------------- PIPELINE ----------------
    persona = persona_detector.detect(user_input)
    retrieved_docs = rag.retrieve(user_input)

    response = response_generator.generate(
        persona,
        user_input,
        retrieved_docs
    )

    # ---------------- TYPING ANIMATION ----------------
    with st.chat_message("assistant"):
        placeholder = st.empty()
        typed_response = ""

        for char in response:
            typed_response += char
            placeholder.markdown(typed_response)
            time.sleep(0.01)   # typing speed

        # ---------------- MARKDOWN SUPPORT ----------------
        placeholder.markdown(response)

        # Save assistant message
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        st.session_state.history.append(f"AI: {response}")

        # ---------------- SOURCES ----------------
        with st.expander("📚 Retrieved Sources"):
            for doc, score in retrieved_docs:
                source = doc.metadata.get("source", "Unknown")
                st.write(f"{source} | score={score:.4f}")

    # ---------------- ESCALATION ----------------
    escalate, reason = escalation_manager.should_escalate(
        user_input,
        retrieved_docs
    )

    if escalate:
        st.error("🚨 Escalation Triggered")

        summary = handoff_generator.generate(
            persona,
            user_input,
            retrieved_docs,
            st.session_state.history
        )

        with st.expander("📄 Handoff Summary"):
            st.write(summary)