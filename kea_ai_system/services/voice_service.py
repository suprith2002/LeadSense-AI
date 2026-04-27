def generate_voice(payload):
    prompt = payload.get("prompt")

    return {
        "type": "voice",
        "output_url": f"voice_generated_for_{prompt}"
    }