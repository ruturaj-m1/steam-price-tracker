import os
from datetime import datetime
import pytest

from utils.driver_factory import DriverFactory

@pytest.fixture(scope="function")
def driver():
    driver = DriverFactory.get_driver()
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        test_driver = item.funcargs.get("driver")

        if test_driver is not None:
            os.makedirs("screenshots", exist_ok=True)

            filename = (
                f"screenshots/{item.name}_"
                f"{datetime.now():%Y%m%d_%H%M%S}.png"
            )

            test_driver.save_screenshot(filename)