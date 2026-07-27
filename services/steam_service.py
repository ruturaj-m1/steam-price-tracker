import re

from api.steam_api import SteamAPI
from pages.game_page import GamePage
from utils.logger import Logger

logger = Logger.get_logger()

class SteamService:

    def __init__(self, driver):

        self.driver = driver
        self.api = SteamAPI()
        self.game_page = GamePage(driver)

    @staticmethod
    def _normalize_discount(value) -> int:
        """Return a plain int percent (no '%' or sign), e.g. 33."""

        if value is None:
            return 0

        if isinstance(value, int):
            return abs(value)

        match = re.search(r"\d+", str(value))
        return int(match.group()) if match else 0

    def get_game_details(self) -> dict:
        app_id = self.game_page.get_app_id()
        logger.info(f"Steam App ID: {app_id}")

        try:
            logger.info("Fetching game details from Steam API")
            game = self.api.get_game_details(app_id)
            price = game.get("price_overview", {})
            return {
                "app_id": app_id,
                "game_name": game.get("name"),
                "current_price": price.get("final_formatted"),
                "original_price": price.get("initial_formatted"),
                "discount": self._normalize_discount(
                    price.get("discount_percent")
                ),
                "currency": price.get("currency"),
                "url": self.game_page.get_current_url(),
                "source": "API"
            }
        except Exception as e:
            logger.error(f"API Failed: {e}")
            logger.info("Falling back to Selenium")
            return {
                "app_id": app_id,
                "game_name": self.game_page.get_game_name(),
                "current_price": self.game_page.get_current_price(),
                "original_price": self.game_page.get_original_price(),
                "discount": self._normalize_discount(
                    self.game_page.get_discount_percentage()
                ),
                "currency": None,
                "url": self.game_page.get_current_url(),
                "source": "UI"
            }

    def close(self):
        self.api.close()