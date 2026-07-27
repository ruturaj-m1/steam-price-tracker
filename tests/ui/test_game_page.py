import pytest
from pages.game_page import GamePage
from pages.home_page import HomePage
from pages.search_page import SearchPage

@pytest.mark.xfail(reason="Intentional failing test", strict=False)
def test_game_details(driver):
    game = "Cyberpunk 2077"
    home = HomePage(driver)
    search = SearchPage(driver)
    details = GamePage(driver)
    home.open_home_page()
    home.search_game(game)
    search.select_game(game)
    game_details = details.get_game_details()
    assert game_details["app_id"].isdigit()
    assert game_details["game_name"] == game
    assert game_details["current_price"] != ""