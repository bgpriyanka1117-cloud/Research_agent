import streamlit as st
from planner import create_plan
from memory import Memory
from llm import call_llm
from tools import run_tool
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Agent Pro",
    page_icon="🤖",
    layout="wide"
)

# ---------------- GLOBAL CSS ----------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.7)),
    url("https://images.unsplash.com/photo-1518770660439-4636190af475");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

html, body, [class*="css"], .stMarkdown, .stText {
    color: white !important;
}

p, span, div, label, li {
    color: white !important;
}

h1, h2, h3 {
    color: #00f5ff !important;
    text-align: center;
}

section[data-testid="stSidebar"] {
    background: rgba(0,0,0,0.88) !important;
    backdrop-filter: blur(12px);
    border-right: 1px solid rgba(255,255,255,0.1);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

.block {
    background: rgba(0,0,0,0.5);
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<h1>🤖 Smart AI Agent</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;'>Priyanka's Agent ...🤖</h3>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Plan → Think → Act → Answer</p>", unsafe_allow_html=True)

# ---------------- SESSION ----------------
if "memory" not in st.session_state:
    st.session_state.memory = Memory()

if "chat" not in st.session_state:
    st.session_state.chat = []

# ---------------- SIDEBAR DASHBOARD ----------------
with st.sidebar:

    st.markdown("## ⚙️ Control Panel")

    # 👇 MODEL INFO
    st.markdown("### 🤖 Model Info")
    st.success("Model: llama-3.3-70b-versatile")
    st.info("Provider: Groq API")

    st.markdown("---")

    # 🔧 TOOL STATUS
    st.markdown("### 🔧 Tools Status")
    st.success("🧮 Calculator: Active")
    st.success("🌐 Web Search: Active")
    st.success("🧠 Planner: Active")

    st.markdown("---")

    # 📊 TOKEN INFO
    st.markdown("### 📊 Usage Limit")
    st.warning("⚠️ Daily Token Limit: 100,000")
    st.error("❌ Used: Depends on API usage")

    st.markdown("---")

    # 💡 WARNING BOX
    st.info("""
💡 Tip:
If agent stops responding:
- Wait 20–30 min
- OR reduce steps
- OR upgrade Groq plan
""")

    st.markdown("---")

    # 🧹 RESET BUTTON
    if st.button("🧹 Clear Memory"):
        st.session_state.memory = Memory()
        st.session_state.chat = []
        st.success("Memory Reset Done!")

# ---------------- CHAT HISTORY ----------------
for role, msg in st.session_state.chat:
    with st.chat_message(role):
        st.markdown(msg)

# ---------------- USER INPUT ----------------
query = st.chat_input("💬 Ask your AI agent...")

if query:
    st.session_state.chat.append(("user", query))

    with st.chat_message("user"):
        st.markdown(query)

    # ---------------- PLANNING ----------------
    with st.chat_message("assistant"):
        with st.expander("🧠 Planning Phase"):
            plan = create_plan(query)
            st.markdown(f"<div class='block'>{plan}</div>", unsafe_allow_html=True)

    st.session_state.memory.add("Plan:\n" + plan)

    # ---------------- EXECUTION ----------------
    logs = []
    final_answer = ""

    with st.spinner("🤖 Agent is thinking..."):

        for step in range(2):  # optimized

            prompt = st.session_state.memory.get_context() + f"\nUser: {query}"

            try:
                response = call_llm(prompt)

            except Exception as e:
                error_msg = str(e)

                if "429" in error_msg or "rate_limit_exceeded" in error_msg:
                    st.error("🚫 Daily Token Limit Reached (Groq API)")
                    st.warning("⏳ Try again later or upgrade plan")
                    st.info("💡 Reduce agent steps to save tokens")
                    st.stop()
                else:
                    st.error(f"Error: {e}")
                    st.stop()

            logs.append(f"🤖 {response}")
            st.session_state.memory.add(response[-400:])

            # TOOL EXECUTION
            if "Action:" in response:
                try:
                    action_line = response.split("Action:")[1].strip()
                    tool_name = action_line.split("[")[0]
                    tool_input = action_line.split("[")[1].rstrip("]")

                    result = run_tool(tool_name, tool_input)

                    logs.append(f"🔧 Observation: {result}")
                    st.session_state.memory.add(f"Observation: {result}")

                except Exception as e:
                    logs.append(f"⚠️ Tool error: {e}")

            # FINAL ANSWER
            if "Final Answer:" in response:
                final_answer = response.split("Final Answer:")[-1].strip()
                break

        if not final_answer:
            final_answer = response

    # ---------------- OUTPUT ----------------
    with st.chat_message("assistant"):

        with st.expander("⚙️ Agent Steps"):
            for log in logs:
                st.markdown(f"<div class='block'>{log}</div>", unsafe_allow_html=True)
                time.sleep(0.05)

        st.markdown("### ✅ Final Answer")
        st.success(final_answer)

    st.session_state.chat.append(("assistant", final_answer))