import streamlit as st
from openai import OpenAI
import time
import random

# ====================== APP KONFIG ======================\nst.set_page_config(\n    page_title="DEEPSEEK FLIPPER",\n    page_icon="🔄",\n    layout="wide",              # besser für Handy\n    initial_sidebar_state="expanded"\n)\n
# Dark-Futuristic Design\nst.markdown("""
<style>\n    .main { background-color: #0a0a0a; color: #00ffcc; font-family: monospace; }\n    .stChatMessage { background-color: #1a1a1a; border-radius: 12px; padding: 1rem; margin: 0.5rem 0; }\n    .stChatInput { background-color: #1a1a1a; color: #00ffcc; }\n    .jarvis { color: #00ffcc; font-weight: bold; }\n</style>\n""", unsafe_allow_html=True)\nst.title("🔄 DEEPSEEK FLIPPER")\nst.markdown("**Jarvis – dein interner KI-Agent ist online.**")

# ====================== SIDEBAR ======================\nwith st.sidebar:\n    st.header("⚙️ Steuerung")\n    api_key = st.text_input("DeepSeek API-Key", type="password", value=st.session_state.get("api_key", ""))\n    \n    if api_key:\n        st.session_state.api_key = api_key\n        st.success("Key akzeptiert")\n    \n    model = st.selectbox(\n        "Jarvis Modus",\n        ["deepseek-chat", "deepseek-reasoner"],\n        index=1,  # reasoner = stärker / denkt länger\n        help="reasoner ist intelligenter, chat ist schneller"\n    )\n    \n    st.markdown("---")\n    st.caption("Jarvis kann später mit Tools erweitert werden (Rechner, Internet, Dateien, Kalender …)")

# ====================== CHAT VERLAUF ======================\nif "messages" not in st.session_state:\n    st.session_state.messages = [\n        {\n            "role": "system",\n            "content": """Du bist Jarvis, der smarte, trockene und extrem hilfsbereite KI-Assistent von DEEPSEEK FLIPPER.\nDu sprichst immer auf Deutsch, bist kurz angebunden und nennst den User Boss. Schreibe Code, Analysen und Tipps."""\n        }\n    ]\n
# Chat-Verlauf anzeigen\nfor msg in st.session_state.messages:\n    if msg["role"] != "system":\n        with st.chat_message(msg["role"]):\n            st.markdown(msg["content"])

# ====================== CHAT INPUT ======================\nif prompt := st.chat_input("Was soll Jarvis für dich erledigen?"):\n    st.session_state.messages.append({"role": "user", "content": prompt})\n    with st.chat_message("user"):\n        st.markdown(prompt)\n
    # Jarvis antwortet (Streaming)\n    with st.chat_message("assistant"):\n        message_placeholder = st.empty()\n        full_response = ""\n        \n        client = OpenAI(\n            api_key=st.session_state.api_key,\n            base_url="https://api.deepseek.com"\n        )\n        \n        stream = client.chat.completions.create(\n            model=model,\n            messages=st.session_state.messages,\n            stream=True,\n            temperature=0.7\n        )\n        \n        for chunk in stream:\n            if chunk.choices[0].delta.content:\n                full_response += chunk.choices[0].delta.content\n                message_placeholder.markdown(full_response + "▌")\n                time.sleep(0.01)\n        \n        message_placeholder.markdown(full_response)\n    \n    st.session_state.messages.append({"role": "assistant", "content": full_response})

# ====================== FUN-FEATURE: FLIPPER ======================\nst.markdown("---")\ncol1, col2 = st.columns([1, 1])\nwith col1:\n    if st.button("🎲 COIN FLIP (Flipper aktivieren)", type="primary"):\n        result = "KOPF" if random.random() < 0.5 else "ZAHL"\n        st.success(f"**FLIPPER sagt: {result} !**")\n        st.balloons()\n
with col2:\n    st.caption("Klicke hier für einen schnellen KI-gestützten Münzwurf – Jarvis kommentiert später auch Entscheidungen 😉")

# ====================== ERWEITERUNGS-TIPP ======================\nst.sidebar.markdown("---")\nst.sidebar.info("""
**So erweiterst du Jarvis zum echten Super-Agenten:**\n
1. Tools hinzufügen (function calling) → DeepSeek unterstützt es nativ\n2. LangChain / CrewAI einbinden\n3. Datei-Upload, Web-Suche, Kalender, E-Mail, etc.\n4. Voice-Input mit Whisper\n5. Lokale Modelle (später mit Ollama)\n""")