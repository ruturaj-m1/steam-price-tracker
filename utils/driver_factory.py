from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config.browser_config import BrowserConfig
from utils.logger import Logger

logger = Logger.get_logger()

class DriverFactory:

    @staticmethod
    def get_driver():
        logger.info("Launching Chrome Browser")
        options = webdriver.ChromeOptions()
        if BrowserConfig.HEADLESS:
            options.add_argument("--headless=new")

        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        driver.implicitly_wait(BrowserConfig.IMPLICIT_WAIT)
        driver.set_page_load_timeout(
            BrowserConfig.PAGE_LOAD_TIMEOUT
        )
        logger.info("Browser Launched Successfully")
        return driver