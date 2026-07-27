from api.validators import SteamAPIValidator

def test_validate_price():
    data = {
        "currency": "INR",
        "initial": 2999,
        "final": 1799,
        "discount_percent": 40
    }
    SteamAPIValidator.validate_price(data)

def test_validate_currency():
    data = {
        "currency": "INR"
    }
    SteamAPIValidator.validate_currency(data)