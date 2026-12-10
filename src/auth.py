import hashlib

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def login(username: str, password: str, stored_hash: str) -> bool:
    return bool(username) and hash_password(password) == stored_hash
