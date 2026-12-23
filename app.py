import streamlit as st

from voice_control import MENU_TE, install_voice_hooks, voice_panel

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Agri Digital Twin",
    layout="wide",
    initial_sidebar_state="expanded"
)
install_voice_hooks()

# =========================
# GLOBAL HEADER + CSS (UNCHANGED)
# =========================
st.markdown("""
<style>
    [data-testid="stSidebarNav"] {
        display: none !important;
    }

    .main-title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
        color: #1f7a4f;
        margin-bottom: 5px;
    }

    .sub-title {
        text-align: center;
        font-size: 16px;
        color: gray;
        margin-bottom: 30px;
    }

    section[data-testid="stSidebar"] {
        width: 300px !important;
    }
</style>

<div class="main-title">🌾 AI Agriculture Digital Twin</div>
<div class="sub-title">Intelligent Simulation • Yield Prediction • Sustainability AI</div>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR: LANGUAGE + VOICE
# =========================
st.sidebar.title("📌 Navigation")

lang_display = st.sidebar.selectbox("🌐 Language", ["English", "తెలుగు"])
st.session_state.lang = "en" if lang_display == "English" else "te"

voice_panel(st.session_state.lang)  # must stay above the menu

# =========================
# MENU
# =========================
# The chosen page lives in "menu"; the radio gets one key per language so the
# selection survives a language switch.
lang = st.session_state.lang
radio_key = f"menu_{lang}"
st.session_state.setdefault("menu", "Dashboard")
st.session_state[radio_key] = st.session_state.menu


def remember_page():
    st.session_state.menu = st.session_state[radio_key]


st.sidebar.radio(
    "Menu",
    list(MENU_TE),
    key=radio_key,
    on_change=remember_page,
    format_func=lambda m: MENU_TE[m] if lang == "te" else m,
    label_visibility="collapsed",
)
menu = st.session_state.menu

# =========================
# PAGE ROUTING
# =========================
if menu == "Dashboard":
    import pages.dashboard as p
    p.show()

elif menu == "Yield Prediction":
    import pages.yield_page as p
    p.show()

elif menu == "Demand Prediction":
    import pages.demand_page as p
    p.show()

elif menu == "Sustainability":
    import pages.sustainability_page as p
    p.show()

elif menu == "Simulation":
    import pages.simulation as p
    p.show()

elif menu == "Explainability":
    import pages.explainability_page as p
    p.show()
