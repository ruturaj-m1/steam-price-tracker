from pages.home_page import HomePage
from pages.search_page import SearchPage
from services.price_checker import PriceChecker

def test_price_checker(driver):
    home = HomePage(driver)
    search = SearchPage(driver)
    home.open_home_page()
    home.search_game("Cyberpunk 2077")
    search.select_game("Cyberpunk 2077")
    checker = PriceChecker(driver)
    result = checker.check_price(
        target_price=999999,
        recipient_email="test@example.com"
    )
    assert result is True
    checker.close()