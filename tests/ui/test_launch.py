from config.config import Config
from utils.logger import Logger

logger = Logger.get_logger()

def test_launch_steam(driver):
    logger.info("Opening Steam")
    driver.get(Config.settings["steam"]["base_url"])
    assert "Steam" in driver.title
    logger.info("Steam Opened Successfully")