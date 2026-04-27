def validate_input(name, email, message):
    if not name or not email or not message:
        return False, "All fields are required."

    if "@" not in email:
        return False, "Invalid email format."

    return True, "Valid input"