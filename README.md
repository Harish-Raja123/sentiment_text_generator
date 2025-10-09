AI Sentiment-Aligned Text Generator
Objective


The goal is to build an AI-powered text generator that understands the sentiment (positive, negative, neutral) of a user’s input prompt and generates text aligned with that emotion.

Features

Automatic Sentiment Detection using a pretrained Hugging Face model.

AI Text Generation aligned with detected sentiment using GPT-2.

Interactive Frontend built with Streamlit.

Optional Controls for:

Manual sentiment override

Adjustable paragraph length



How It Works

User Input: You type a prompt (e.g., “I’m so happy today!”)

Sentiment Analysis: The system detects the sentiment (positive, negative, or neutral)

Text Generation: GPT-2 generates a paragraph reflecting the detected sentiment

Display: The generated text is displayed in the Streamlit UI

Models Used

Sentiment Analysis: transformers pipeline (distilbert-base-uncased-finetuned-sst-2-english)

Text Generation: gpt2 model from Hugging Face
tech Stack
Component-	Technology
Frontend	-Streamlit
ML Framework-	Hugging Face Transformers
Language-	Python
Deployment (Optional)-	Streamlit Cloud / Heroku
possible Enhancements

Add login/authentication

Support multiple languages

Save generated outputs to a database

Allow fine-tuning models for better sentiment alignment

Challenges Faced

Large model download time (~500MB for GPT-2)

Handling neutral sentiment outputs

Maintaining coherence in generated text

Conclusion

This project demonstrates the integration of Natural Language Processing (NLP) techniques — combining sentiment analysis and text generation to create an emotionally intelligent AI writer.

Author

Harish R
B.Tech – Artificial Intelligence & Data Science

harishraja704@gmail.com
 Local URL: http://localhost:8501
 Network URL: http://10.74.115.10:8501
