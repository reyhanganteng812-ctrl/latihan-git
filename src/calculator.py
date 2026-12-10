DISCOUNT_RULES = {
    "bronze": 0.05,
    "silver": 0.10,
    "gold": 0.20,
}

def calculate_discount(price: float, tier: str) -> float:
    rate = DISCOUNT_RULES.get(tier.lower(), 0.0)
    return price * (1 - rate)
