from preprocess import clean_text

positive_words = ["good", "great", "excellent", "happy"]
negative_words = ["bad", "poor", "sad", "terrible"]

def get_sentiment(text):
    
    text = clean_text(text)
    
    score = 0
    
    for word in text.split():
        if word in positive_words:
            score += 1
        elif word in negative_words:
            score -= 1
    
    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"


if __name__ == "__main__":
    
    print(get_sentiment("This is a great product"))
    print(get_sentiment("This is bad"))