import os

import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selene import browser
from dotenv import load_dotenv

from helpers import attach

def pytest_addoption(parser):
    parser.addoption('--browser_version', default='160.0')

@pytest.fixture(scope='function')
def setup_browser(request):
    options = Options()
    browser_version = request.config.getoption('--browser_version')
    selenoid_capabilities = {
        "browserName": "chrome",
        "browserVersion": browser_version,
        "selenoid:options": {
            "enableVNC": True,
            "enableVideo": True
        }
    }
    options.capabilities.update(selenoid_capabilities)

    load_dotenv()
    selenoid_login = os.getenv('LOGIN')
    selenoid_password = os.getenv('PASSWORD')
    selenoid_url = os.getenv('SELENOID_URL', 'selenoid.qa.guru')

    driver = webdriver.Remote(
        command_executor=f"https://{selenoid_login}:{selenoid_password}@{selenoid_url}/wd/hub",
        options=options
    )

    browser.config.driver = driver
    browser.config.timeout = 2
    browser.config.window_width = 1920
    browser.config.window_height = 1080
    browser.config.base_url = 'https://demoqa.com'

    yield browser

    attach.add_screenshot(browser)
    attach.add_logs(browser)
    attach.add_html(browser)
    attach.add_video(browser, selenoid_url)

    browser.quit()