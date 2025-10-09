import streamlit as st
from transformers import pipeline

# Set up the app title
st.set_page_config(page_title="AI Sentiment Text Generator", layout="centered")
st.title(" AI Sentiment-Aligned Text Generator")

# Initialize sentiment analysis and text generation pipelines
@st.cache_resource
def load_pipelines():
    sentiment_analyzer = pipeline("sentiment-analysis")
    text_generator = pipeline("text-generation", model="gpt2")
    return sentiment_analyzer, text_generator

sentiment_analyzer, text_generator = load_pipelines()

# User input
user_input = st.text_area("Enter your prompt here:", placeholder="Type something and click Generate...")

if st.button("Generate"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter a prompt first!")
    else:
        with st.spinner("Analyzing sentiment..."):
            sentiment = sentiment_analyzer(user_input)[0]['label']

        st.write(f"**Detected Sentiment:** {sentiment}")

        # Adjust text prompt based on sentiment
        sentiment_prompt = f"Write a {sentiment.lower()} paragraph about: {user_input}"

        with st.spinner("Generating text..."):
            output = text_generator(sentiment_prompt, max_length=150, num_return_sequences=1)
            generated_text = output[0]['generated_text']

        st.success("Generated Text:")
        st.write(generated_text)
