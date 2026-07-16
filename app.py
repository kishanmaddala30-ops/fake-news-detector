import streamlit as st

st.title("🔍 Fake News Detection System")

st.write("Nuvvu news ikkada paste cheyyali 👇")

news_input = st.text_area("News article ikkada paste cheyyi", height=200)

if st.button("Check Cheyyi"):
    if news_input:
        # Ippudu temporary ga fake result chupistundi
        st.warning("⚠️ Idi Fake News ayi undochu - 92.34%")
    else:
        st.error("Please news article paste cheyyi")
        
