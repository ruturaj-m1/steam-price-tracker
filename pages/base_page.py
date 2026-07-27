from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.browser_config import BrowserConfig
from utils.logger import Logger

logger = Logger.get_logger()

class BasePage:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, BrowserConfig.EXPLICIT_WAIT)

    def open(self, url: str):
        logger.info(f"Opening URL: {url}")
        self.driver.get(url)

    def find_element(self, locator: tuple):
        logger.info(f"Finding Element: {locator}")
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator: tuple):
        logger.info(f"Finding Elements: {locator}")
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def click(self, locator: tuple):
        logger.info(f"Clicking: {locator}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator: tuple, text: str):
        logger.info(f"Typing: {text}")
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        return self.find_element(locator).text

    def get_attribute(self, locator: tuple, attribute: str):
        return self.find_element(locator).get_attribute(attribute)

    def is_displayed(self, locator: tuple) -> bool:
        return self.find_element(locator).is_displayed()

    def get_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    def refresh(self):
        logger.info("Refreshing Page")
        self.driver.refresh()

    def back(self):
        logger.info("Going Back")
        self.driver.back()

    def forward(self):
        logger.info("Going Forward")
        self.driver.forward()

    def quit(self):
        logger.info("Closing Browser")
        self.driver.quit()