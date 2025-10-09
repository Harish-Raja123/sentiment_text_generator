import streamlit as st
from sentiment_analysis import analyze_sentiment
from text_generator import generate_text

st.set_page_config(page_title="AI Sentiment Text Generator", layout="centered")
st.title("🧠 AI Sentiment-Aligned Text Generator")

user_input = st.text_area("Enter your prompt here:", placeholder="Type something and click Generate...")

sentiment_override = st.selectbox("Override sentiment (optional):", ["Auto", "POSITIVE", "NEGATIVE", "NEUTRAL"])
length = st.slider("Generated text length:", min_value=50, max_value=300, value=150)

if st.button("Generate"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter a prompt first!")
    else:
        if sentiment_override == "Auto":
            sentiment = analyze_sentiment(user_input)
        else:
            sentiment = sentiment_override

        st.write(f"**Detected Sentiment:** {sentiment}")

        generated_text = generate_text(user_input, sentiment, length)
        st.success("✅ Generated Text:")
        st.write(generated_text)
