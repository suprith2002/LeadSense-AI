def generate_image(payload):
    prompt = payload.get("prompt")

    return {
        "type": "image",
        "output_url": f"image_generated_for_{prompt}"
    }