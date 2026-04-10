import os
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from config.settings import config
from utils.logger import get_logger

# Create logger
logger = get_logger("TestSetup")

# Install ChromeDriver once (Parallel Safe)
CHROME_DRIVER_PATH = ChromeDriverManager().install()


# Add custom command line options
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        choices=["chrome", "firefox", "safari"],
        help="Choose browser: chrome, firefox, safari"
    )

    parser.addoption(
        "--headless",
        action="store_true",
        help="Run browser in headless mode"
    )

    parser.addoption(
        "--env",
        action="store",
        default="qa",
        choices=["qa", "dev", "stage", "prod"],
        help="Environment to run tests"
    )

    parser.addoption(
        "--ssl",
        action="store_true",
        help="Ignore SSL certificate errors"
    )

    parser.addoption(
        "--incognito",
        action="store_true",
        help="Run browser in incognito/private mode"
    )

    parser.addoption(
        "--adblock",
        action="store_true",
        help="Enable ad blocking (Chrome only)"
    )

    parser.addoption(
        "--remote",
        action="store",
        default=None,
        help="Remote Selenium Grid URL"
    )


# Base URL Fixture
@pytest.fixture(scope="function")
def base_url(request):
    env = request.config.getoption("--env")
    url = config["urls"].get(env)
    logger.info(f"Selected environment: {env} -> {url}")
    return url


# Driver Setup Fixture
@pytest.fixture(scope="function")
def setup(request):

    browser = request.config.getoption("--browser_name").lower()
    headless = request.config.getoption("--headless")
    ssl = request.config.getoption("--ssl")
    incognito = request.config.getoption("--incognito")
    adblock = request.config.getoption("--adblock")
    remote = request.config.getoption("--remote")

    worker = (
        request.config.workerinput["workerid"]
        if hasattr(request.config, "workerinput")
        else "main"
    )

    logger.info("========== Test Setup Started ==========")
    logger.info(f"Worker: {worker}")
    logger.info(f"Selected browser: {browser}")
    logger.info(f"Headless: {headless}")
    logger.info(f"SSL Ignore: {ssl}")
    logger.info(f"Incognito: {incognito}")
    logger.info(f"Adblock: {adblock}")
    logger.info(f"Remote Grid: {remote}")

    driver = None

    try:
        if browser == "chrome":
            logger.info("Initializing Chrome browser")

            options = ChromeOptions()

            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            options.add_argument("--disable-infobars")
            options.add_argument("--disable-extensions")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-blink-features=AutomationControlled")

            if headless:
                options.add_argument("--headless=new")
                options.add_argument("--window-size=1920,1080")

            if incognito:
                options.add_argument("--incognito")

            if ssl:
                options.add_argument("--ignore-certificate-errors")
                options.add_argument("--allow-insecure-localhost")
                options.set_capability("acceptInsecureCerts", True)

            if remote:
                driver = webdriver.Remote(
                    command_executor=remote,
                    options=options
                )
            else:
                service = ChromeService(CHROME_DRIVER_PATH)
                driver = webdriver.Chrome(service=service, options=options)

            logger.info(f"Chrome browser launched successfully on {worker}")

            if adblock and driver:
                try:
                    driver.execute_cdp_cmd("Network.enable", {})
                    driver.execute_cdp_cmd(
                        "Network.setBlockedURLs",
                        {
                            "urls": [
                                "*doubleclick.net*",
                                "*googlesyndication.com*",
                                "*ads.google.com*",
                                "*tracking*",
                                "*analytics*"
                            ]
                        }
                    )
                    logger.info("Adblock enabled")
                except Exception as e:
                    logger.warning(f"Adblock could not be enabled: {e}")

        elif browser == "firefox":
            logger.info("Initializing Firefox browser")
            options = FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            if incognito:
                options.add_argument("-private")
            if ssl:
                options.accept_insecure_certs = True
            if remote:
                driver = webdriver.Remote(command_executor=remote, options=options)
            else:
                service = FirefoxService(GeckoDriverManager().install())
                driver = webdriver.Firefox(service=service, options=options)
            if adblock:
                logger.warning("Adblock is not supported for Firefox.")

        elif browser == "safari":
            logger.info("Initializing Safari browser")
            if headless:
                raise ValueError("Safari does not support headless mode")
            driver = webdriver.Safari()
            if adblock:
                logger.warning("Adblock is not supported for Safari.")

        else:
            logger.error(f"Unsupported browser provided: {browser}")
            raise ValueError(f"Unsupported browser: {browser}")

        driver.implicitly_wait(config["timeouts"]["implicit_wait"])

        logger.info(
            f"Implicit wait set to {config['timeouts']['implicit_wait']} seconds"
        )

        yield driver

    except WebDriverException as e:
        logger.error(f"WebDriver failed to start: {e}")
        raise RuntimeError(f"WebDriver failed to start: {e}")

    except Exception as e:
        logger.error(f"Unexpected error during setup: {e}")
        raise

    finally:
        if driver:
            logger.info(f"Closing browser on {worker}")
            driver.quit()
            logger.info("Browser closed successfully")

        logger.info("========== Test Setup Finished ==========")


# ---------- Page Fixtures ----------
@pytest.fixture
def home_page(setup, base_url):
    from Pages.Home_Page import HomePage

    logger.info("Loading Home Page")

    page = HomePage(setup)
    page.load(base_url)

    logger.info("Home Page loaded successfully")

    return page


# Test Start/End Logging Hooks
def pytest_runtest_setup(item):
    logger.info(f"========== START TEST: {item.name} ==========")


def pytest_runtest_teardown(item):
    logger.info(f"========== END TEST: {item.name} ==========")


# Screenshot on Failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when in ("setup", "call") and report.failed:

        driver = item.funcargs.get("setup")

        if driver and config["reporting"]["screenshot_on_failure"]:

            folder = config["reporting"]["screenshot_folder"]
            os.makedirs(folder, exist_ok=True)

            time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            file_name = f"{folder}/{item.name}_{time}.png"

            driver.save_screenshot(file_name)

            logger.error(f"Screenshot saved: {file_name}")


