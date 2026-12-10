from src.auth import hash_password, login

def test_login_valid():
    hashed = hash_password("rahasia123")
    assert login("budi", "rahasia123", hashed) is True
