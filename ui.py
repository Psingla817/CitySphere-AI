import base64
from pathlib import Path

import streamlit as st

from Agents import ask_agent


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="CitySphere AI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================================
# PATHS
# ==========================================================

BASE_DIR = Path(__file__).parent

ASSETS = BASE_DIR / "assets"
STYLES = BASE_DIR / "styles"

CITY_LOGO = ASSETS / "city.png"
BACKGROUND = ASSETS / "background.png"


# ==========================================================
# HELPERS
# ==========================================================

def image_to_base64(path: Path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def load_css():
    with open(STYLES / "style.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True,
        )


def set_background():

    encoded = image_to_base64(BACKGROUND)

    st.markdown(
        f"""
        <style>

        .stApp {{
            background:
                linear-gradient(
                    rgba(8,17,32,.72),
                    rgba(8,17,32,.88)
                ),
                url("data:image/png;base64,{encoded}");

            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        /* DO NOT override the sidebar */
        [data-testid="stSidebar"] {{
            background: rgba(13,23,48,.92);
            backdrop-filter: blur(12px);
        }}

        /* Main page width */
        .block-container {{
            max-width: 1350px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )


load_css()
set_background()


# ==========================================================
# SESSION STATE
# ==========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.image(str(CITY_LOGO), width=165)

    st.markdown(
        """
<div class="sidebar-title">
CitySphere AI
</div>

<div class="sidebar-sub">
Your Intelligent City Companion
</div>
""",
        unsafe_allow_html=True,
    )

    st.divider()

    st.subheader("⚡ AI Stack")

    st.markdown(
        """
<div class="power-card">🦜 LangChain Agent</div>

<div class="power-card">🤖 Mistral Small</div>

<div class="power-card">🌤 OpenWeather API</div>

<div class="power-card">📰 Tavily Search</div>
""",
        unsafe_allow_html=True,
    )

    st.divider()

    st.subheader("💬 Sample Prompts")

    st.info("Weather in Delhi")

    st.info("News in Tokyo")

    st.info("Weather in London")

    st.info("Latest news in Mumbai")

    st.divider()

    st.caption("Built with Streamlit + LangChain")


# ==========================================================
# HERO
# ==========================================================

left, right = st.columns([1.45, 1])

with left:

    st.markdown(
        """
# 🌍 CitySphere AI

### Your Intelligent City Companion
"""
    )

    st.markdown(
        """
Real-time **Weather**, **Breaking News**, and an **AI-powered City Assistant**
built using **LangChain**, **Mistral AI**, **OpenWeather**, and **Tavily Search**.

Ask naturally:

- *What's the weather in Paris?*
- *Latest news in Tokyo*
- *Weather in Mumbai tomorrow*
"""
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            """
<div class="badge">
🌤 Weather
</div>
""",
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            """
<div class="badge">
📰 News
</div>
""",
            unsafe_allow_html=True,
        )

    with c3:
        st.markdown(
            """
<div class="badge">
🤖 AI
</div>
""",
            unsafe_allow_html=True,
        )

with right:

    st.image(
        str(CITY_LOGO),
        use_container_width=True,
    )


st.markdown("<br>", unsafe_allow_html=True)


# ==========================================================
# FEATURES
# ==========================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """
<div class="feature-card">

<div class="feature-icon">
🌤
</div>

<div class="feature-title">
Live Weather
</div>

<div class="feature-text">

Receive accurate temperature,
humidity and weather conditions
for cities around the world.

</div>

</div>
""",
        unsafe_allow_html=True,
    )

with col2:

    st.markdown(
        """
<div class="feature-card">

<div class="feature-icon">
📰
</div>

<div class="feature-title">
Latest News
</div>

<div class="feature-text">

Stay informed with important
headlines and events happening
across different cities.

</div>

</div>
""",
        unsafe_allow_html=True,
    )

with col3:

    st.markdown(
        """
<div class="feature-card">

<div class="feature-icon">
🤖
</div>

<div class="feature-title">
AI Assistant
</div>

<div class="feature-text">

Ask questions naturally and
receive intelligent responses
powered by your LangChain agent.

</div>

</div>
""",
        unsafe_allow_html=True,
    )


st.markdown("<br><br>", unsafe_allow_html=True)

# ===========================
# PART 2 STARTS HERE
# ===========================
# ==========================================================
# CHAT
# ==========================================================

st.markdown("---")

st.subheader("💬 Chat with CitySphere AI")

st.caption(
    "Ask about weather, city information or the latest news."
)

# Display previous conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Welcome message for first launch
if len(st.session_state.messages) == 0:

    with st.chat_message("assistant"):

        st.markdown("""
                    <div class="welcome-card">
            
👋 **Welcome to CitySphere AI!**

I can help you with:

- 🌤 Real-time weather
- 📰 Latest city news
- 🤖 General city questions

So lets start!
</div>
""", unsafe_allow_html=True)
        


prompt = st.chat_input(
    "Ask anything about a city..."
)

if prompt:

    # --------------------------
    # USER MESSAGE
    # --------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # --------------------------
    # ASSISTANT
    # --------------------------

    with st.chat_message("assistant"):

        placeholder = st.empty()

        with st.spinner("CitySphere AI is thinking..."):

            try:

                answer = ask_agent(prompt)

            except Exception as e:
                answer = f"❌ Error:\n\n{e}"
            placeholder.markdown(answer)
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    }
                )