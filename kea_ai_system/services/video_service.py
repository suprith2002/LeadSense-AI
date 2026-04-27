def generate_video(payload):
    prompt = payload.get("prompt")

    return {
        "type": "video",
        "output_url": f"video_generated_for_{prompt}"
    }