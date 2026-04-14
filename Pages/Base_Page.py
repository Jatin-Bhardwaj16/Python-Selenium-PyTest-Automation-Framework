from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from config.settings import config
from utils.logger import get_logger
import time
import platform


class BasePage:

    # ===== Initialization =====
    def __init__(self, driver, timeout=None):
        self.driver = driver
        timeout = timeout or config["timeouts"]["explicit_wait"]
        self.wait = WebDriverWait(driver, timeout)
        self.actions = ActionChains(driver)
        self.logger = get_logger(self.__class__.__name__)
        self.logger.info("BasePage initialized")

    # ===== Navigation =====
    def open(self, url):
        self.logger.info(f"Opening URL: {url}")
        self.driver.get(url)

    def get_title(self):
        title = self.driver.title
        self.logger.info(f"Page title: {title}")
        return title

    def get_current_url(self):
        url = self.driver.current_url
        self.logger.info(f"Current URL: {url}")
        return url

    def get_page_source(self):
        self.logger.info("Fetching page source")
        return self.driver.page_source

    def refresh(self):
        self.logger.info("Refreshing page")
        self.driver.refresh()

    def go_back(self):
        self.logger.info("Navigating back")
        return self.driver.back()

    def go_forward(self):
        self.logger.info("Navigating forward")
        return self.driver.forward()

    def close_current_window(self):
        self.logger.info("Closing current window")
        return self.driver.close()

    # ===== Waits & Conditions =====
    def sleep(self, seconds):
        self.logger.info(f"Sleeping for {seconds} seconds")
        time.sleep(seconds)

    def wait_for_title(self, title):
        self.logger.info(f"Waiting for title: {title}")
        self.wait.until(EC.title_contains(title))

    def wait_for_url(self, url_part):
        self.logger.info(f"Waiting for URL to contain: {url_part}")
        self.wait.until(EC.url_contains(url_part))

    def wait_for_invisible(self, locator):
        self.logger.info(f"Waiting for element to be invisible: {locator}")
        self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_until_disappear(self, locator):
        self.logger.info(f"Waiting for element to disappear: {locator}")
        self.wait.until_not(EC.presence_of_element_located(locator))

    def wait_for_new_window(self, expected_windows=3):
        self.logger.info("Waiting for new window")
        self.wait.until(EC.number_of_windows_to_be(expected_windows))

    # ===== Find Elements =====
    def find_visible_element(self, locator):
        self.logger.info(f"Finding visible element: {locator}")
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_present_element(self, locator):
        self.logger.info(f"Finding present element: {locator}")
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible_elements(self, locator):
        self.logger.info(f"Finding visible elements: {locator}")
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(locator))
        except TimeoutException:
            self.logger.warning(f"No visible elements found: {locator}")
            return []

    def find_present_elements(self, locator):
        self.logger.info(f"Finding present elements: {locator}")
        try:
            return self.wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException:
            self.logger.warning(f"No present elements found: {locator}")
            return []

    def find_clickable_element(self, locator):
        self.logger.info(f"Finding clickable element: {locator}")
        return self.wait.until(EC.element_to_be_clickable(locator))

    # ===== Click Actions =====
    def click(self, locator):
        self.logger.info(f"Clicking element: {locator}")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    def js_click(self, locator):
        self.logger.info(f"JS clicking element: {locator}")
        element = self.find_present_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
        return element

    def click_with_fallback(self, locator):
        self.logger.info(f"Clicking element with fallback: {locator}")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except Exception:
            self.logger.warning(f"Normal click failed, using JS click: {locator}")
            self.driver.execute_script("arguments[0].click();", element)
        return element

    def click_by_text(self, locator, text):
        self.logger.info(f"Clicking element by text '{text}' in {locator}")
        elements = self.find_visible_elements(locator)

        for element in elements:
            if element.text.strip() == text:
                element.click()
                return element

        self.logger.error(f"{text} not found in {locator}")
        raise Exception(f"{text} not found")

    # ===== Input Actions =====
    def clear(self, locator):
        self.logger.info(f"Clearing element: {locator}")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        return element

    def clear_and_type(self, locator, text):
        self.logger.info(f"Clearing and typing '{text}' into: {locator}")
        element = self.click(locator)
        element.send_keys(Keys.COMMAND + "a")
        element.send_keys(Keys.DELETE)
        element.send_keys(text)
        return element

    def send_keys(self, locator, text, clear_first=True):
        self.logger.info(f"Sending keys '{text}' to: {locator}")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        if clear_first:
            element.clear()
        element.click()
        element.send_keys(text)
        return element

    # ===== Keyboard Actions =====
    def press_key(self, locator, key):
        self.logger.info(f"Pressing key {key} on element: {locator}")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(key)

    def press_enter(self, locator):
        self.logger.info(f"Pressing ENTER on: {locator}")
        self.press_key(locator, Keys.ENTER)

    def press_tab(self, locator):
        self.logger.info(f"Pressing TAB on: {locator}")
        self.press_key(locator, Keys.TAB)

    # ===== Form Actions =====
    def submit(self, locator):
        self.logger.info(f"Submitting element: {locator}")
        element = self.find_present_element(locator)
        element.submit()
        return element

    # ===== Element Information =====
    def get_text(self, locator):
        self.logger.info(f"Getting text from: {locator}")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text.strip()

    def get_attribute(self, locator, attribute):
        self.logger.info(f"Getting attribute '{attribute}' from: {locator}")
        element = self.find_present_element(locator)
        return element.get_attribute(attribute)

    def get_texts(self, locator):
        self.logger.info(f"Getting texts from elements: {locator}")
        elements = self.find_visible_elements(locator)
        return [e.text.strip() for e in elements]

    def get_count(self, locator):
        self.logger.info(f"Getting count of elements: {locator}")
        return len(self.find_visible_elements(locator))

    # ===== Alerts =====
    def accept_alert(self):
        self.logger.info("Accepting alert")
        alert = self.wait.until(EC.alert_is_present())
        alert.accept()

    def dismiss_alert(self):
        self.logger.info("Dismissing alert")
        alert = self.wait.until(EC.alert_is_present())
        alert.dismiss()

    def accept_prompt_alert(self, text):
        self.logger.info(f"Accepting prompt alert with text: {text}")
        alert = self.wait.until(EC.alert_is_present())
        alert.send_keys(Keys.CONTROL + "a")
        alert.send_keys(Keys.DELETE)
        alert.send_keys(text)
        alert.accept()

    def dismiss_prompt_alert(self, text):
        self.logger.info(f"Dismissing prompt alert with text: {text}")
        alert = self.wait.until(EC.alert_is_present())
        alert.send_keys(Keys.CONTROL + "a")
        alert.send_keys(Keys.DELETE)
        alert.send_keys(text)
        alert.dismiss()

    def get_alert_text(self):
        self.logger.info("Getting alert text")
        alert = self.wait.until(EC.alert_is_present())
        return alert.text

    # ===== Window Handling =====
    def get_window_handle(self):
        self.logger.info("Getting current window handle")
        return self.driver.current_window_handle

    def get_window_handles(self):
        self.logger.info("Getting all window handles")
        return self.driver.window_handles

    # ===== Window Switching =====
    def switch_to_window(self, window_handle):
        self.logger.info(f"Switching to window: {window_handle}")
        self.driver.switch_to.window(window_handle)

    def switch_to_new_window(self):
        self.logger.info("Switching to new window")
        handles = self.get_window_handles()
        self.driver.switch_to.window(handles[-1])

    def switch_to_new_window_new(self):
        self.logger.info("Switching to new window (alternative)")
        current = self.get_window_handle()
        for handle in self.get_window_handles():
            if handle != current:
                self.switch_to_window(handle)
                return handle

        raise RuntimeError("No new window found")

    # ===== Frame Handling =====
    def switch_to_frame(self, locator):
        self.logger.info(f"Switching to frame: {locator}")
        frame = self.find_present_element(locator)
        self.driver.switch_to.frame(frame)

    def wait_and_switch_to_frame(self, locator):
        self.logger.info(f"Waiting and switching to frame: {locator}")
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(locator))

    def switch_to_parent(self):
        self.logger.info("Switching to parent frame")
        self.driver.switch_to.parent_frame()

    def switch_to_default(self):
        self.logger.info("Switching to default content")
        self.driver.switch_to.default_content()

    # ===== Element State Checks =====
    def is_present(self, locator):
        self.logger.info(f"Checking presence of: {locator}")
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            self.logger.warning(f"Element not present: {locator}")
            return False

    def is_visible(self, locator):
        self.logger.info(f"Checking visibility of: {locator}")
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            self.logger.warning(f"Element not visible: {locator}")
            return False

    def is_clickable(self, locator):
        self.logger.info(f"Checking clickable state of: {locator}")
        try:
            self.wait.until(EC.element_to_be_clickable(locator))
            return True
        except TimeoutException:
            self.logger.warning(f"Element not clickable: {locator}")
            return False

    def is_enabled(self, locator):
        self.logger.info(f"Checking enabled state of: {locator}")
        return self.find_present_element(locator).is_enabled()

    def is_selected(self, locator):
        self.logger.info(f"Checking selected state of: {locator}")
        return self.find_present_element(locator).is_selected()
    
    # ===== Mouse Actions =====
    def click_and_hold(self, locator):
        self.logger.info(f"Click and hold on: {locator}")
        self.actions.click_and_hold(self.find_present_element(locator)).perform()

    def release(self, locator):
        self.logger.info(f"Release on: {locator}")
        self.actions.release(self.find_present_element(locator)).perform()

    def drag_and_drop(self, source_locator, target_locator):
        self.logger.info(f"Dragging {source_locator} to {target_locator}")
        source = self.find_present_element(source_locator)
        target = self.find_present_element(target_locator)
        self.actions.drag_and_drop(source, target).perform()

    def drag_by_offset(self, locator, x_offset, y_offset=0):
        self.logger.info(
            f"Dragging {locator} by offset x:{x_offset}, y:{y_offset}"
        )
        element = self.find_visible_element(locator)

        self.actions.move_to_element(element)\
            .click_and_hold()\
            .move_by_offset(x_offset, y_offset)\
            .pause(0.5)\
            .release()\
            .perform()
        self.sleep(1)

    def hover(self, locator):
        self.logger.info(f"Hovering on: {locator}")
        self.actions.move_to_element(self.find_visible_element(locator)).perform()

    def hover_and_click(self, hover_locator, click_locator):
        self.logger.info(f"Hover on {hover_locator} and click {click_locator}")
        hover_element = self.find_visible_element(hover_locator)
        click_element = self.find_clickable_element(click_locator)
        self.actions.move_to_element(hover_element).click(click_element).perform()

    def double_click(self, locator):
        self.logger.info(f"Double clicking on {locator}")
        element = self.find_clickable_element(locator)
        self.actions.double_click(element).perform()
        self.logger.info("Double click performed")

    # ===== Scroll =====
    def scroll_to_element(self, locator):
        self.logger.info(f"Scrolling to element: {locator}")
        self.driver.execute_script("arguments[0].scrollIntoView(true);", locator)

    def scroll_to_web_element(self, locator):
        self.logger.info(f"Scrolling to element: {locator}")

        element = self.driver.find_element(*locator) 

        self.driver.execute_script("arguments[0].scrollIntoView(true);",element)

    def scroll_down(self, pixels=500):
        self.logger.info(f"Scrolling down {pixels} pixels")
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")

    def scroll_up(self, pixels=500):
        self.logger.info(f"Scrolling up {pixels} pixels")
        self.driver.execute_script(f"window.scrollBy(0, -{pixels});")

    def scroll_to_top(self):
        self.logger.info("Scrolling to top")
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_to_bottom(self):
        self.logger.info("Scrolling to bottom")
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    # ===== Clipboard Actions =====
    def copy_paste(self, source_locator, target_locator):

        self.logger.info(f"Copying from {source_locator} and pasting into {target_locator}")

        source = self.find_visible_element(source_locator)
        target = self.find_visible_element(target_locator)

        control_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

        source.click()
        source.send_keys(control_key + "a")
        source.send_keys(control_key + "c")

        self.sleep(1)

        target.click()
        target.send_keys(control_key + "a")
        target.send_keys(control_key + "v")

        self.logger.info("Copy paste completed")

        return target.get_attribute("value")

    def copy_text(self, locator):
        self.logger.info(f"Copying text from: {locator}")
        element = self.find_visible_element(locator)
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.CONTROL + "c")
        copied_value = element.get_attribute("value")
        return copied_value

    def paste_text(self, locator, text=None):
        self.logger.info(f"Pasting text into: {locator}")
        element = self.find_visible_element(locator)
        if text is not None:
            element.send_keys(text)
        else:
            element.send_keys(Keys.CONTROL + "v")
        return element

    # ===== Upload Actions =====
    def upload_file(self, locator, file_path):
        self.logger.info(f"Uploading file '{file_path}' into: {locator}")
        element = self.find_present_element(locator)
        element.send_keys(file_path)

    def upload_files(self, locator, file_paths):
        self.logger.info(f"Uploading multiple files into: {locator}")
        element = self.find_present_element(locator)
        element.send_keys("\n".join(file_paths))

    # ===== Zoom Controls =====
    def set_zoom(self, level=100):
        self.logger.info(f"Setting zoom to {level}%")
        self.driver.execute_script(f"document.body.style.zoom='{level}%'")

    def zoom_in_keyboard(self, times=1):
        self.logger.info(f"Zooming in {times} times via keyboard")
        body = self.driver.find_element("tag name", "body")
        for _ in range(times):
            body.send_keys(Keys.CONTROL, Keys.ADD)

    def zoom_out_keyboard(self, times=1):
        self.logger.info(f"Zooming out {times} times via keyboard")
        body = self.driver.find_element(By.TAG_NAME, "body")
        for _ in range(times):
            body.send_keys(Keys.CONTROL, Keys.SUBTRACT)

    def reset_zoom(self):
        self.logger.info("Resetting zoom to 100%")
        self.driver.execute_script("document.body.style.zoom='100%'")

    # ===== SVG Actions =====
    def click_svg_icon(self, locator):
        self.logger.info(f"Clicking SVG icon: {locator}")
        element = self.find_visible_element(locator)
        self.click_with_fallback(element)
        
    def get_svg_value(self, locator, attribute="fill"):
        self.logger.info(f"Getting SVG attribute '{attribute}' from {locator}")
        value = self.get_attribute(locator, attribute)
        return value

    # ===== Shadow DOM Handling =====
    def get_shadow_root(self, element):
        self.logger.info(f"Getting shadow root for element: {element}")
        return self.driver.execute_script("return arguments[0].shadowRoot", element)
    
    def find_shadow_element(self, shadow_path):
    
        self.logger.info(f"Finding shadow element: {shadow_path}")

        element = self.find_present_element(shadow_path[0])
        shadow_root = self.get_shadow_root(element)

        for locator in shadow_path[1:-1]:
            element = shadow_root.find_element(*locator)
            shadow_root = self.get_shadow_root(element)

        final_element = shadow_root.find_element(*shadow_path[-1])

        return final_element
    
    def find_shadow_elements(self, shadow_path):

        self.logger.info(f"Finding shadow elements: {shadow_path}")

        element = self.find_present_element(shadow_path[0])
        shadow_root = self.get_shadow_root(element)

        for locator in shadow_path[1:-1]:
            element = shadow_root.find_element(*locator)
            shadow_root = self.get_shadow_root(element)

        return shadow_root.find_elements(*shadow_path[-1])