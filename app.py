import streamlit as st
from utils.geminihelper import get_gemini_response, analyze_crop_image
from utils.translations import UI_TEXT
from data.crop import COMMON_CROPS, DISEASE_TIPS
import PIL.Image


st.set_page_config(
    page_title="Tamil Farmer Assistant | விவசாய உதவியாளர்",
    page_icon="🌾",
    layout="centered"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-header { text-align: center; padding: 1rem 0; }
    .chat-user {
        background: #e3f2fd; border-radius: 12px 12px 2px 12px;
        padding: 0.8rem; margin: 0.5rem 0 0.5rem auto; width: fit-content; max-width: 85%;
    }
    .chat-bot {
        background: #f1f8e9; border-radius: 12px 12px 12px 2px;
        padding: 0.8rem; margin: 0.5rem auto 0.5rem 0; width: fit-content; max-width: 90%;
        border-left: 4px solid #4caf50;
    }
    .tip-box {
        background: #fff8e1; border-left: 4px solid #f9a825;
        padding: 1rem; border-radius: 4px; margin: 10px 0;
    }
    .disease-card {
        background: #fce4ec; border-radius: 8px; padding: 10px; margin: 5px 0;
    }
</style>
""", unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "language" not in st.session_state:
    st.session_state.language = "English"

# ── Localization Helper ───────────────────────────────────────────────────────
# Map UI text based on selection
current_lang = "Tamil" if "தமிழ்" in st.session_state.language else "English"
t = UI_TEXT[current_lang]

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"## ⚙️ {t['settings']}")
    
    selected_lang = st.radio(
        "🌐 Language / மொழி",
        ["English", "தமிழ் (Tamil)", "Both / இரண்டும்"],
        index=0 if st.session_state.language == "English" else 1
    )
    if selected_lang != st.session_state.language:
        st.session_state.language = selected_lang
        st.rerun()

    st.markdown("---")
    st.markdown(f"### 🌱 {t['crop_select']}")
    selected_crop = st.selectbox(
        "Crop / பயிர்",
        ["None / எதுவும் இல்லை"] + COMMON_CROPS
    )

    st.markdown("---")
    if st.button(f"🗑️ {t['clear_btn']}", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="main-header">
    <h2>🌾 {t['title']}</h2>
    <p style="color:#555;">{t['subtitle']}</p>
</div>
""", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([f"💬 {t['tab_chat']}", f"📷 {t['tab_detect']}", f"📚 {t['tab_guide']}"])

# ─── TAB 1: CHAT ──────────────────────────────────────────────────────────────
with tab1:
    # Display History
    for msg in st.session_state.messages:
        role_class = "chat-user" if msg["role"] == "user" else "chat-bot"
        icon = "🧑‍🌾" if msg["role"] == "user" else "🌾"
        # Change this line in your loop
        st.markdown(f'<div class="{role_class}" style="color: #1a1a1a;">{icon} {msg["content"]}</div>', unsafe_allow_html=True)
        

        
    # Input Area
    with st.container():
        user_input = st.chat_input(t['chat_placeholder'])
        if user_input:
            st.session_state.messages.append({"role": "user", "content": user_input})
            st.rerun()

    # Generate Response
    if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
        with st.spinner(t['thinking']):
            crop_ctx = selected_crop if selected_crop != "None / எதுவும் இல்லை" else None
            response = get_gemini_response(st.session_state.messages[-1]["content"], st.session_state.language, crop_ctx)
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.rerun()

# ─── TAB 2: DISEASE DETECTION ────────────────────────────────────────────────
with tab2:
    st.markdown(f"### {t['upload_label']}")
    uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png"])

    if uploaded_file:
        st.image(uploaded_file, width=300)
        if st.button(f"🔍 {t['detect_btn']}", type="primary"):
            with st.spinner(t['analysing']):
                img_bytes = uploaded_file.getvalue()
                analysis = analyze_crop_image(img_bytes, st.session_state.language)
                st.markdown(f'<div class="chat-bot">{analysis}</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"#### 📖 {t['tab_detect']} - Quick Tips")
    for crop, diseases in DISEASE_TIPS.items():
        with st.expander(f"🌱 {crop}"):
            for d in diseases:
                st.markdown(f"""
                <div class="disease-card">
                    <b>{d['name']}</b><br>
                    <small>Symptoms: {d['symptoms']}</small><br>
                    <i>Treatment: {d['treatment']}</i>
                </div>
                """, unsafe_allow_html=True)

# ─── TAB 3: FARMING GUIDE ────────────────────────────────────────────────────
with tab3:
    st.markdown(f"### 📚 {t['tab_guide']}")
    st.info("Check this section for seasonal calendars and government scheme info.")
    
    guide_data = {
        "English": "Visit [TNAU Agri Portal](https://agritech.tnau.ac.in/) for official guides.",
        "Tamil": "[TNAU வேளாண் இணையதளத்தை](https://agritech.tnau.ac.in/ta/) பார்வையிடவும்."
    }
    st.write(guide_data[current_lang])