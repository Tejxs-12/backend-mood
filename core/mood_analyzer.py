from textblob import TextBlob

def analyze_mood(text: str):
    """
    Simple sentiment analysis → returns mood tag and confidence
    """
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity  # -1 to 1
    confidence = abs(polarity)

    if polarity > 0.2:
        mood = "happy"
    elif polarity < -0.2:
        # Detect keywords for stress/anxious/sad
        if any(word in text.lower() for word in ["anxious", "stress", "panic"]):
            mood = "stressed"
        elif "sad" in text.lower():
            mood = "sad"
        else:
            mood = "neutral"
    else:
        mood = "neutral"

    return mood, confidence