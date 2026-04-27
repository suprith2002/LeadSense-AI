def generate_response(name, lead_type):

    if lead_type == "HOT":
        return f"Hi {name}, let's discuss pricing and next steps."

    elif lead_type == "WARM":
        return f"Hi {name}, here are more details about our product."

    else:
        return f"Hi {name}, thanks for visiting! Let me know if you need anything."