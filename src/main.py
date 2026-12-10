from src.auth import hash_password, login
from src.calculator import calculate_discount
from src.validator import validate_email


def main() -> None:
    email = "budi@example.com"
    if validate_email(email):
        hashed = hash_password("rahasia123")
        logged_in = login("budi", "rahasia123", hashed)
        final_price = calculate_discount(100000, "silver")
        print(f"Login: {logged_in}, Harga setelah diskon: {final_price}")


if __name__ == "__main__":
    main()
