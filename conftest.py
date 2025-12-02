import pytest
from selenium import webdriver


@pytest.fixture
def launch_browser():
    driver = webdriver.Edge()
    driver.get("https://www.guvi.in/")
    driver.maximize_window()
    return driver