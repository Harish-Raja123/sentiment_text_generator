from transformers import pipeline

text_gen_model = pipeline("text-generation", model="gpt2")

def generate_text(prompt, sentiment, max_length=150):
   
    sentiment_prompt = f"Write a {sentiment.lower()} paragraph about: {prompt}"
    output = text_gen_model(sentiment_prompt, max_length=max_length, num_return_sequences=1)
    return output[0]['generated_text']
