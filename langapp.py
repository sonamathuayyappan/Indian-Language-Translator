from deep_translator import GoogleTranslator
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Indian Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("Indian Language Translator")

st.write("Translate text into multiple Indian and global languages while promoting unity and communication.")

# Text Input
text = st.text_area("Enter text to translate:")

# Language Options
language_options = {
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Bengali": "bn",
    "Gujarati": "gu",
    "Marathi": "mr",
    "Punjabi": "pa",
    "Urdu": "ur",
    "English": "en"
}

# Dropdown
target = st.selectbox("Choose language:", list(language_options.keys()))

# Translate Button
if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter text before translating.")
    else:
        translated_text = GoogleTranslator(
            source="auto",
            target=language_options[target]
        ).translate(text)

        st.success("Translated Text:")
        st.write(translated_text)

        # Download Button
        st.download_button(
            label="Download Translation",
            data=translated_text,
            file_name="translated_text.txt",
            mime="text/plain"
        )

# Footer
st.markdown("---")
st.markdown("Developed as part of CodeAlpha Internship Project")
