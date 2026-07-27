from api.steam_api import SteamAPI

def test_get_game_details():
    api = SteamAPI()
    game = api.get_game_details("1091500")
    assert game["steam_appid"] == 1091500
    api.close()

def test_get_price():
    api = SteamAPI()
    price = api.get_current_price("1091500")
    assert price is not None
    api.close()

def test_get_discount():
    api = SteamAPI()
    discount = api.get_discount_percent("1091500")
    assert isinstance(discount, int)
    api.close()