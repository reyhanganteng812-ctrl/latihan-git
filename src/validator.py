def validate_email(email: str) -> bool:
    if not email or not email.strip():
        raise ValueError("Email tidak boleh kosong.")
    return "@" in email and "." in email.split("@")[-1]
