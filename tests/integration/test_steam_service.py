from pages.home_page import HomePage
from pages.search_page import SearchPage
from services.steam_service import SteamService

def test_get_game_details(driver):
    game_name = "Cyberpunk 2077"
    home = HomePage(driver)
    search = SearchPage(driver)
    home.open_home_page()
    home.search_game(game_name)
    search.select_game(game_name)
    service = SteamService(driver)
    details = service.get_game_details()
    assert details["app_id"].isdigit()
    assert details["game_name"] is not None
    assert details["current_price"] is not None
    assert details["source"] in ["API", "UI"]
    service.close()