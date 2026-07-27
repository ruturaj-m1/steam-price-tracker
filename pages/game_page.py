import re
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class GamePage(BasePage):

    GAME_NAME = (By.ID,"appHubAppName")

    FINAL_PRICE = (By.CSS_SELECTOR,"div.game_purchase_price.price")

    DISCOUNT_PRICE = (By.CSS_SELECTOR,"div.discount_final_price")

    ORIGINAL_PRICE = (By.CSS_SELECTOR,"div.discount_original_price")

    DISCOUNT_PERCENT = (By.CSS_SELECTOR,"div.discount_pct")

    def get_game_name(self) -> str:
        return self.get_text(self.GAME_NAME)

    def get_current_price(self) -> str:
        try:
            return self.get_text(self.DISCOUNT_PRICE)
        except Exception:
            return self.get_text(self.FINAL_PRICE)

    def get_original_price(self) -> str:
        try:
            return self.get_text(self.ORIGINAL_PRICE)
        except Exception:
            return self.get_current_price()

    def get_discount_percentage(self) -> str:
        try:
            return self.get_text(self.DISCOUNT_PERCENT)
        except Exception:
            return "0%"

    def get_app_id(self) -> str:
        url = self.get_current_url()

        match = re.search(
            r"/app/(\d+)/",
            url
        )

        if not match:
            raise ValueError("Steam App ID not found.")
        return match.group(1)

    def get_game_details(self) -> dict:
        return {
            "app_id": self.get_app_id(),
            "game_name": self.get_game_name(),
            "current_price": self.get_current_price(),
            "original_price": self.get_original_price(),
            "discount": self.get_discount_percentage(),
            "url": self.get_current_url()
        }