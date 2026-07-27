import streamlit as st
from groq import Groq

# Page setup
st.set_page_config(page_title="Fake News Detector", page_icon="🔍", layout="centered")

st.title("🔍 Fake News Detector")
st.write("News paste chey, AI Real aa Fake aa chepthundi")

# ===== DEBUG LINE =====
st.write("API Key Status:", st.secrets.get("GROQ_API_KEY", "❌ Key Not Found"))
st.write("Key Length:", len(st.secrets.get("GROQ_API_KEY", "")))
# ======================

# Groq client
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# Input box
news_text = st.text_area("News Article paste chey:", height=200, placeholder="Example: ISRO Chandrayaan-4 ni 2026 lo launch chesthundi...")

# Button
if st.button("Check Cheyyi", type="primary"):
    if news_text.strip() == "":
        st.warning("Mundhu news paste chey bro")
    else:
        with st.spinner("AI analyze chesthundi..."):
            try:
                messages = [
                    {
                        "role": "system", 
                        "content": "You are a fake news detector. Read the news and respond ONLY in this format:\nVerdict: REAL or FAKE\nReason: 2-3 lines lo enduku ani cheppu\nConfidence: High/Medium/Low"
                    },
                    {
                        "role": "user", 
                        "content": news_text
                    }
                ]
                
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile", # Updated model
                    messages=messages,
                    temperature=0.3,
                    max_tokens=300
                )
                
                result = response.choices[0].message.content
                
                st.success("Result:")
                st.write(result)
                
            except Exception as e:
                st.error(f"Error: {e}")
                st.info("API Key check chey lekapothe Groq server down undochu")

st.markdown("---")
st.caption("Powered by Groq + Llama 3.3")