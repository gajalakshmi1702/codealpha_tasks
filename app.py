import streamlit as st
from deep_translator import MyMemoryTranslator

st.set_page_config(page_title="Language Translator", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.write("CodeAlpha AI Internship - Task 1")

# Input Text
source_text = st.text_area("Translate panna vendiya text-a type pannunga:", height=150)

# Language Selection (MyMemory uses standard locale codes)
languages = {
    "English": "en-GB",
    "Tamil": "ta-IN",
    "Hindi": "hi-IN",
    "French": "fr-FR",
    "Spanish": "es-ES",
    "German": "de-DE"
}

col1, col2 = st.columns(2)
with col1:
    src_lang = st.selectbox("Source Language:", list(languages.keys()), index=0)
with col2:
    dest_lang = st.selectbox("Target Language:", list(languages.keys()), index=1)

# Translate Button
if st.button("Translate"):
    if source_text.strip():
        try:
            translated = MyMemoryTranslator(source=languages[src_lang], target=languages[dest_lang]).translate(source_text)
            st.subheader("Translated Text:")
            st.code(translated, language=None)
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please edhaavadhu text enter pannunga.")
