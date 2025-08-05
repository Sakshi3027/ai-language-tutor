import streamlit as st
from language_tutor import practice_language

st.set_page_config(page_title="Mini Language Tutor", layout="centered")
st.title("Mini Language Tutor")
st.markdown("Corrects phrases in a selected language and explains grammar mistakes.")

# Input: Phrase
phrase = st.text_area("Enter a sentence in your target language:", height=150)

# Input: Language selection
language = st.selectbox("Select language:", ["Spanish", "French", "German", "Italian", "Japanese"])

# Button
if st.button("Correct and Explain"):
    if not phrase.strip():
        st.warning("Please enter a phrase.")
    else:
        with st.spinner("Analyzing..."):
            result = practice_language(phrase, language)
            st.success("Correction complete!")
            st.markdown("### Feedback")
            st.markdown(result)