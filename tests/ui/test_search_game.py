from pages.home_page import HomePage
from pages.search_page import SearchPage

def test_open_game_page(driver):
    home_page = HomePage(driver)
    search_page = SearchPage(driver)
    game_name = "Cyberpunk 2077"
    home_page.open_home_page()
    home_page.search_game(game_name)
    search_page.select_game(game_name)
    assert game_name.lower() in driver.title.lower()