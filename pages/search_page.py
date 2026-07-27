from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SearchPage(BasePage):

    SEARCH_RESULTS = (By.CSS_SELECTOR, "a.search_result_row")
    GAME_TITLE = (By.CSS_SELECTOR, "span.title")

    def select_game(self, game_name: str):
        games = self.find_elements(self.SEARCH_RESULTS)
        needle = game_name.lower()
        for game in games:
            title = game.find_element(*self.GAME_TITLE).text.strip()
            if needle in title.lower():
                game.click()
                return
        raise Exception(f"{game_name} not found in search results.")