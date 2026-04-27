from services.image_service import generate_image
from services.video_service import generate_video
from services.voice_service import generate_voice

def route_request(content_type, payload):
    if content_type == "image":
        return generate_image(payload)
    elif content_type == "video":
        return generate_video(payload)
    elif content_type == "voice":
        return generate_voice(payload)
    else:
        raise ValueError("Invalid type")

def safe_generate(func, payload):
    try:
        return func(payload)
    except:
        return {"error": "fallback triggered"}