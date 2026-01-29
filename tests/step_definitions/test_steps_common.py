import pytest
from pytest_bdd import given

from pages.homepage import HomePage
from utilities.logger import get_logger

logger = get_logger(__name__)

# ----------Fixtures--------------
@pytest.fixture
def home_page(driver):
    # Creating homepage object
    return HomePage(driver)


# ----------------Step definitions--------------
@given('The user opens the GUVI homepage')
def launch_webpage(driver, home_page):
    logger.info("Opening GUVI homepage")
    driver.get("https://www.guvi.in/")
    home_page.close_mini_popup()

