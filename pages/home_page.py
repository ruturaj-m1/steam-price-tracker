from selenium.webdriver.common.by import By

from config.config import Config
from pages.base_page import BasePage

class HomePage(BasePage):

    SEARCH_BOX = (By.XPATH,"//input[@placeholder='Search the store']")
    SEARCH_BUTTON = (By.XPATH,"//button[@type='submit']")

    def open_home_page(self):
        country = Config.settings["steam"].get("country", "us")
        base_url = Config.settings["steam"]["base_url"]
        self.open(f"{base_url}/?cc={country}")

    def search_game(self, game_name: str):
        self.type(self.SEARCH_BOX, game_name)
        self.click(self.SEARCH_BUTTON)