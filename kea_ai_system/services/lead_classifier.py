def classify_lead(message: str) -> str:
    message = message.lower()

    hot_keywords = ["price", "buy", "purchase", "cost", "demo"]
    warm_keywords = ["info", "details", "features", "know"]

    if any(word in message for word in hot_keywords):
        return "HOT"
    elif any(word in message for word in warm_keywords):
        return "WARM"
    else:
        return "COLD"