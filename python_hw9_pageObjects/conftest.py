import os

import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selene import browser

from helpers import attach

@pytest.fixture(scope='function')
def setup_browser(request):
    options = Options()
    selenoid_capabilities = {
        "browserName": "chrome",
        "browserVersion": "158.0",
        "selenoid:options": {
            "enableVNC": True,
            "enableVideo": True
        }
    }
    options.capabilities.update(selenoid_capabilities)

    selenoid_url = os.getenv('SELENOID_URL', 'selenoid.qa.guru')
    print(os.getenv('SELENOID_URL'))

    driver = webdriver.Remote(
        command_executor=f"https://qa_engineer:-aAb_-4gs53FD@{selenoid_url}/wd/hub",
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