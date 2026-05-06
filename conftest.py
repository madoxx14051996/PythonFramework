import os
from dataclasses import replace

import pytest
import pytest_html
from pytest_html.extras import extra
from selenium import webdriver
driver = None

def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome")

@pytest.fixture(scope="function")
def browser_instance(request):
    global driver
    browser_name = request.config.getoption("--browser_name")

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()

        # 🔥 Disable password popups
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False
        }

        options.add_experimental_option("prefs", prefs)

        driver = webdriver.Chrome(options=options)

    elif browser_name == "firefox":
        driver = webdriver.Firefox()

    else:
        raise ValueError("Browser not supported")

    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()

    extra = getattr(report, "extras", [])

    if report.when == "call":
        xfail = hasattr(report, "wasxfail")

        if (report.skipped and xfail) or (report.failed and not xfail):

            # Get driver from fixture
            driver = item.funcargs.get("browser_instance")

            if driver:
                reports_dir = os.path.join(os.path.dirname(__file__), "screenshot_failed_TC")
                os.makedirs(reports_dir, exist_ok=True)

                file_name = os.path.join(
                    reports_dir,
                    report.nodeid.replace("::", "_") + ".png"
                )

                driver.save_screenshot(file_name)

                if pytest_html:
                    html = f'<div><img src="{file_name}" style="width:300px;height:200px;" onclick="window.open(this.src)"/></div>'
                    extra.append(pytest_html.extras.html(html))

    report.extras = extra