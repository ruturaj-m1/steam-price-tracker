from pages.home_page import HomePage

def test_search_game(driver):
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.search_game("Cyberpunk 2077")
    assert "search" in driver.current_url.lower()