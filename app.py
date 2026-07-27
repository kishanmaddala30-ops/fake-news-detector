import streamlit as st
from groq import Groq

# 1. Groq Client
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

st.title("🔍 Fake News Detection System")
st.write("Nuvvu news ikkada paste cheyyali 👇")

news_input = st.text_area("News article ikkada paste cheyyi", height=200)

SYSTEM_PROMPT = """
You are AI BUDDY's Fake News Detector. Created by MADDALA SAI NARASING KISHAN.
Analyze the news and give verdict. Be fair.

If official sources like PIB, ISRO, Govt, BBC, Reuters unnayi → REAL
If "Click link", "Share", no source → FAKE

Output:
### Verdict: [REAL / FAKE / MISLEADING]
### Confidence: [%]
### Reason: [Explain in Telugu + English]
### How to Verify: [2 steps]
"""

if st.button("Check Cheyyi", type="primary"):
    if news_input:
        with st.spinner("Analyzing..."):
            messages = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": news_input}
            ]
            response = client.chat.completions.create(
                model="llama-3.1-70b-versatile",
                messages=messages
            )
            result = response.choices[0].message.content
            st.success("Analysis Complete!")
            st.markdown(result)
    else:
        st.error("Please news article paste cheyyi bro")

st.divider()
st.caption("**Created & Developed by: MADDALA SAI NARASING KISHAN**")

