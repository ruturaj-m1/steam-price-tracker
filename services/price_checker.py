from services.email_service import EmailService
from services.steam_service import SteamService
from utils.helpers import parse_price
from utils.logger import Logger

logger = Logger.get_logger()

class PriceChecker:

    def __init__(self, driver):
        self.steam_service = SteamService(driver)
        self.email_service = EmailService()

    def check_price(self, target_price: float, recipient_email: str) -> bool:
        game_details = self.steam_service.get_game_details()
        current_price = parse_price(game_details["current_price"])

        if current_price is None:
            logger.warning("No price available for this game; skipping check.")
            return False
        logger.info(f"Current Price: {current_price}")
        logger.info(f"Target Price: {target_price}")

        if current_price <= target_price:
            logger.info("Price dropped. Sending email.")
            self.email_service.send_price_alert(
                recipient_email,
                game_details
            )
            return True
        logger.info("Price has not dropped.")
        return False

    def close(self):
        self.steam_service.close()