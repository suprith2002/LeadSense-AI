def suggest_action(lead_type: str) -> str:

    if lead_type == "HOT":
        return "Schedule a sales call"

    elif lead_type == "WARM":
        return "Send follow-up email"

    else:
        return "Add to newsletter"