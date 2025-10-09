from transformers import pipeline

sentiment_model = pipeline("sentiment-analysis")

def analyze_sentiment(text):
    result = sentiment_model(text)[0]
    label = result['label']
    if label.lower() in ["positive"]:
        return "POSITIVE"
    elif label.lower() in ["negative"]:
        return "NEGATIVE"
    else:
        return "NEUTRAL"
