from Pages.Helpers_Page import HelpersPage
from Locators.Home_Page_Locators import HomePageLocators
from selenium.webdriver.support import expected_conditions as EC
import requests


class HomePage(HelpersPage):

    # ===== Page Load =====
    def load(self, url):
        self.logger.info(f"Loading Home Page: {url}")
        self.open(url)
        return self

    def get_sub_title(self):
        self.logger.info("Getting sub title")
        return self.get_text(HomePageLocators.SUB_TITLE_LOCATOR)

    # ===== Generic Form Actions =====
    def fill_field(self, locator, text):
        self.logger.info(f"Filling field {locator} with text: {text}")
        self.send_keys(locator, text)

    def get_field_value(self, locator, attribute):
        self.logger.info(f"Getting field value from {locator}, attribute: {attribute}")
        return self.get_attribute(locator, attribute)

    # ===== Form Fields =====
    def enter_name(self, text):
        self.logger.info(f"Entering name: {text}")
        self.fill_field(HomePageLocators.NAME_LOCATOR, text)

    def get_name(self):
        self.logger.info("Getting name value")
        return self.get_field_value(HomePageLocators.NAME_LOCATOR, "value")

    def enter_email(self, text):
        self.logger.info(f"Entering email: {text}")
        self.fill_field(HomePageLocators.EMAIL_LOCATOR, text)

    def get_email(self):
        self.logger.info("Getting email value")
        return self.get_field_value(HomePageLocators.EMAIL_LOCATOR, "value")

    def enter_phone(self, text):
        self.logger.info(f"Entering phone: {text}")
        self.fill_field(HomePageLocators.PHONE_LOCATOR, text)

    def get_phone(self):
        self.logger.info("Getting phone value")
        return self.get_field_value(HomePageLocators.PHONE_LOCATOR, "value")

    def enter_address(self, text):
        self.logger.info(f"Entering address: {text}")
        self.fill_field(HomePageLocators.ADDRESS_LOCATOR, text)

    def get_address(self):
        self.logger.info("Getting address value")
        return self.get_field_value(HomePageLocators.ADDRESS_LOCATOR, "value")
    
    def get_mobile_labels(self):

        self.logger.info("Getting mobile labels from Mobiles section")

        labels_locator = HomePageLocators.MOBILE_LABELS_LOCATOR

        element = self.find_visible_element(labels_locator)
        self.actions.move_to_element(element).perform()
        self.logger.info("Moved to Mobile Labels section")

        elements = self.find_visible_elements(labels_locator)

        labels = []

        for element in elements:
            text = element.text.strip()
            if text:
                self.logger.info(f"Found mobile label: {text}")
                labels.append(text)

        self.logger.info(f"All mobile labels: {labels}")

        return labels

    # ===== Header Navigation =====
    def get_header_titles(self):
        self.logger.info("Getting header titles")
        titles = []
        links = self.find_visible_elements(HomePageLocators.HEADER_LINKTEXT_LOCATOR)
        for i in range(len(links)):
            links = self.find_visible_elements(HomePageLocators.HEADER_LINKTEXT_LOCATOR)
            self.logger.info(f"Clicking header link index: {i}")
            links[i].click()
            titles.append(self.get_title())
            self.go_back()
            self.find_visible_element(HomePageLocators.HEADER_LINKTEXT_LOCATOR)
        return titles

    # ===== Search =====
    def search(self, text):
        self.logger.info(f"Searching for: {text}")
        self.clear(HomePageLocators.SEARCH_BAR_LOCATOR)
        self.send_keys(HomePageLocators.SEARCH_BAR_LOCATOR, text)
        self.press_enter(HomePageLocators.SEARCH_BAR_LOCATOR)
        return self.get_attribute(HomePageLocators.SEARCH_BAR_LOCATOR, "value")

    # ===== Search Results =====
    def get_search_results_titles(self):
        self.logger.info("Getting search result titles")
        titles = []
        parent = self.get_window_handle()
        results = self.find_visible_elements(HomePageLocators.SEARCH_RESULTS_LOCATOR)
        for i in range(len(results)):
            links = self.find_visible_elements(HomePageLocators.SEARCH_RESULTS_LOCATOR)
            self.logger.info(f"Opening search result index: {i}, text: '{links[i].text.strip()}'")
            links[i].click()
            self.switch_to_new_window_new()
            title = self.get_title()
            self.logger.info(f"Search result page title: '{title}'")
            titles.append(title)
            self.close_current_window()
            self.switch_to_window(parent)
        self.logger.info(f"Collected search result titles: {titles}")
        return titles

    # ===== More External Link =====
    def get_more_link_title(self):
        self.logger.info("Getting more link title")
        parent = self.get_window_handle()
        more_link = HomePageLocators.MORE_LINKTEXT_LOCATOR
        self.scroll_to_web_element(more_link)
        self.click(more_link)
        self.switch_to_new_window_new()
        self.wait_for_url("wikipedia")
        self.wait_for_title("Wikipedia")
        title = self.get_title()
        self.close_current_window()
        self.switch_to_window(parent)
        return title

    # ===== Dynamic Button =====
    def dynamic_button(self):
        button = HomePageLocators.DYNAMIC_BUTTON_LOCATOR
        initial = self.get_text(button)
        self.click(button)
        self.find_visible_element(HomePageLocators.DYNAMIC_STOP_BUTTON_LOCATOR)
        after_start = self.get_text(button)
        self.click(button)
        self.find_visible_element(HomePageLocators.DYNAMIC_START_BUTTON_LOCATOR)
        after_stop = self.get_text(button)
        return initial, after_start, after_stop

    # ===== Alerts =====
    def simple_accept_alert(self):
        self.logger.info("Handling simple alert")
        self.click(HomePageLocators.SIMPLE_ALERT_BUTTON_LOCATOR)
        simple_alert_text = self.get_alert_text()
        self.accept_alert()
        return simple_alert_text

    def confirmation_alert(self):
        self.logger.info("Handling confirmation alert")
        self.click(HomePageLocators.CONFIRMATION_ALERT_BUTTON_LOCATOR)
        confirmation_text = self.get_alert_text()
        self.dismiss_alert()
        return confirmation_text

    def prompt_accept_alert(self, text):
        self.logger.info(f"Handling prompt alert with text: {text}")
        self.click(HomePageLocators.PROMPT_ALERT_BUTTON_LOCATOR)
        prompt_text = self.get_alert_text()
        self.accept_prompt_alert(text)
        return prompt_text

    # ===== Windows & Tabs =====
    def new_tab(self):
        self.logger.info("Opening new tab")
        parent_window = self.get_window_handle()
        self.click(HomePageLocators.NEW_TAB_BUTTON_LOCATOR)
        self.switch_to_new_window_new()
        title = self.get_title()
        self.close_current_window()
        self.switch_to_window(parent_window)
        return title

    def pop_up_window(self):
        self.logger.info("Opening popup windows")
        parent_window = self.get_window_handle()
        old_handles = self.get_window_handles()
        self.click(HomePageLocators.POPUP_WINDOWS_BUTTON_LOCATOR)
        self.wait.until(EC.number_of_windows_to_be(len(old_handles) + 2))
        new_handles = self.get_window_handles()
        popup_windows = []
        for handle in new_handles:
            if handle not in old_handles:
                popup_windows.append(handle)
        titles = []
        for window in popup_windows:
            self.switch_to_window(window)
            title = self.get_title()
            self.logger.info(f"Popup title: {title}")
            titles.append(title)
            self.close_current_window()
        self.switch_to_window(parent_window)
        self.logger.info(f"Collected popup titles: {titles}")
        return titles
    
    def open_laptop_links_and_get_titles(self):
        self.logger.info("Opening laptop links and getting titles")
        titles = []

        links_locator = HomePageLocators.LAPTOP_LINKS_LOCATOR

        for i in range(len(self.find_visible_elements(links_locator))):

            links = self.find_visible_elements(links_locator)
            self.logger.info(f"Clicking laptop link index: {i}")

            link = links[i]
            self.scroll_to_element(link)
            link.click()

            titles.append(self.get_title())
            self.go_back()

        return titles

    # ===== Radio Buttons =====
    def click_all_radio_buttons(self):
        self.logger.info("Clicking all radio buttons")
        radio_buttons = self.find_visible_elements(HomePageLocators.RADIO_BUTTONS_LOCATOR)
        selected_values = []
        for radio in radio_buttons:
            value = radio.get_attribute("value")
            if radio.is_enabled() and not radio.is_selected():
                self.logger.info(f"Clicking radio button with value: {value}")
                radio.click()
                selected_values.append(value)
            else:
                self.logger.info(f"Skipping radio button with value: {value} (enabled={radio.is_enabled()}, selected={radio.is_selected()})")
        self.logger.info(f"Selected radio values: {selected_values}")
        return selected_values
    

    # ===== Checkboxes =====
    def check_boxes(self):
        self.logger.info("Clicking all checkboxes")
        selected_values = []
        checkboxes = self.find_visible_elements(HomePageLocators.CHECKBOXES_LOCATOR)
        for i in range(len(checkboxes)):
            boxes = self.find_visible_elements(HomePageLocators.CHECKBOXES_LOCATOR)
            box = boxes[i]
            value = box.get_attribute("value")
            if box.is_enabled() and not box.is_selected():
                self.logger.info(f"Clicking checkbox with value: {value}")
                box.click()
                selected_values.append(value)
            else:
                self.logger.info(f"Skipping checkbox with value: {value} (enabled={box.is_enabled()}, selected={box.is_selected()})")
        self.logger.info(f"Selected checkbox values: {selected_values}")
        return selected_values


    # ===== Dropdowns =====
    def select_country_dropdown(self, text=None, value=None, index=None):
        self.logger.info("Selecting country from dropdown")
        dropdown = HomePageLocators.COUNTRY_LOCATOR
        if text:
            self.logger.info(f"Selecting by text: {text}")
            self.select_by_text(dropdown, text)
        elif value:
            self.logger.info(f"Selecting by value: {value}")
            self.select_by_value(dropdown, value)
        elif index is not None:
            self.logger.info(f"Selecting by index: {index}")
            self.select_by_index(dropdown, index)
        selected = self.get_selected_option(dropdown)
        options = self.get_dropdown_options(dropdown)
        multi = self.is_multi_select(dropdown)
        return selected, options, multi

    def colors(self, text=None, value=None, index=None):
        self.logger.info("Selecting colors from dropdown")
        dropdown = HomePageLocators.COLORS_LOCATOR
        multi = self.is_multi_select(dropdown)
        if multi and isinstance(text, list):
            for t in text:
                self.logger.info(f"Selecting by text: {t}")
                self.select_by_text(dropdown, t)
        else:
            if text is not None:
                self.logger.info(f"Selecting by text: {text}")
                self.select_by_text(dropdown, text)
            elif value is not None:
                self.logger.info(f"Selecting by value: {value}")
                self.select_by_value(dropdown, value)
            elif index is not None:
                self.logger.info(f"Selecting by index: {index}")
                self.select_by_index(dropdown, index)
            else:
                self.logger.warning("No selection argument provided")
        if multi:
            selected_options = self.get_all_selected_options(dropdown)
        else:
            selected_options = []
            selected_options.append(self.get_selected_option(dropdown))
        all_options = self.get_dropdown_options(dropdown)
        return selected_options, all_options, multi

    def sorted_list(self):
        self.logger.info("Handling sorted list dropdown")
        dropdown = HomePageLocators.SORTED_LIST_LOCATOR
        multi = self.is_multi_select(dropdown)
        if not multi:
            raise ValueError("Sorted list dropdown is not multi-select")
        animals_to_select = ["Cat", "Dog", "Deer", "Lion"]
        self.logger.info(f"Animals to select: {animals_to_select}")
        for animal in animals_to_select:
            self.select_by_text(dropdown, animal)
        selected_options = self.get_all_selected_options(dropdown)
        self.logger.info(f"Selected animals: {selected_options}")
        self.deselect_all_options(dropdown)
        after_deselect = self.get_all_selected_options(dropdown)
        self.logger.info(f"After deselect: {after_deselect}")
        return selected_options, after_deselect
    
    # ===== Scrolling Dropdown =====
    def select_scrolling_dropdown(self, item):

        self.logger.info(f"Selecting {item} from scrolling dropdown")

        dropdown = self.find_visible_element(HomePageLocators.SCROLLING_DROPDOWN_LOCATOR)
        dropdown.click()
        dropdown.clear()
        dropdown.send_keys("Item")

        options = self.find_present_elements(HomePageLocators.SCROLLING_DROPDOWN_OPTIONS)

        self.logger.info(f"Available options: {[opt.text for opt in options]}")

        for opt in options:
            if opt.text.strip() == item:
                opt.click()
                self.logger.info(f"{item} selected")
                break

        selected_value = self.find_visible_element(HomePageLocators.SCROLLING_DROPDOWN_LOCATOR).get_attribute("value")

        self.logger.info(f"Final selected value: {selected_value}")

        return selected_value

    # ===== Hover Mouse Actions =====
    def hover_point_me(self):
        self.logger.info("Hovering over 'POINT_ME' and interacting with submenus")
        self.logger.info("Hovering and clicking 'MOBILES'")
        self.hover(HomePageLocators.POINT_ME_LOCATOR)
        self.hover_and_click(HomePageLocators.POINT_ME_LOCATOR, HomePageLocators.MOBILES_LOCATOR)
        self.refresh()
        self.logger.info("Hovering and clicking 'LAPTOPS'")
        self.hover(HomePageLocators.POINT_ME_LOCATOR)
        self.hover_and_click(HomePageLocators.POINT_ME_LOCATOR, HomePageLocators.LAPTOPS_LOCATOR)

    # ===== Copy Paste Keyboard =====
    def copy_paste_text(self):
        self.logger.info("Running copy paste action")
        self.scroll_to_web_element(HomePageLocators.FIELD1_LOCATOR)
        self.copy_paste(HomePageLocators.FIELD1_LOCATOR, HomePageLocators.FIELD2_LOCATOR)
        value = self.get_attribute(HomePageLocators.FIELD2_LOCATOR,"value")
        return value

    # ===== Double Click =====
    def double_click_field1(self):
        self.logger.info("Double clicking on 'COPY_TEXT' field")
        self.scroll_to_web_element(HomePageLocators.COPY_TEXT_LOCATOR)
        self.double_click(HomePageLocators.COPY_TEXT_LOCATOR)
        self.wait.until(EC.text_to_be_present_in_element_value(HomePageLocators.FIELD2_LOCATOR,"Hello World!"))
        value = self.get_attribute(HomePageLocators.FIELD2_LOCATOR,"value")
        self.logger.info(f"Value in FIELD2 after double click: '{value}'")
        return value

    # ===== Drag Drop =====
    def drag_drop(self):
        self.logger.info("Starting drag-and-drop action")
        self.drag_and_drop(HomePageLocators.SOURCE_LOCATOR, HomePageLocators.TARGET_LOCATOR)
        self.logger.info("Drag-and-drop action performed successfully")
        target_text = self.get_text(HomePageLocators.TARGET_LOCATOR)
        self.logger.info(f"Target box text after drag-and-drop: '{target_text}'")
        return target_text

    # ===== Date Pickers =====
    def date_picker1(self, target_date):
        self.send_keys(HomePageLocators.DATE_PICKER1_LOCATOR, target_date)
        value = self.get_attribute(HomePageLocators.DATE_PICKER1_LOCATOR, "value")
        return value

    def date_picker2(self, month, year, day):
        self.logger.info(f"Selecting date {day}-{month}-{year}")
        self.click(HomePageLocators.DATE_PICKER_2_LOCATOR)
        self.find_visible_element(HomePageLocators.DATE_PICKER_2_YEAR_LOCATOR)
        self.select_by_text(HomePageLocators.DATE_PICKER_2_YEAR_LOCATOR, year)
        self.select_by_text(HomePageLocators.DATE_PICKER_2_MONTH_LOCATOR, month)
        dates = self.find_visible_elements(HomePageLocators.DATE_PICKER_2_ALL_DATES_LOCATOR)
        for date in dates:
            if date.text == str(day):
                date.click()
                break
        return self.get_attribute(HomePageLocators.DATE_PICKER_2_LOCATOR,"value")

    def date_picker2_new(self, target_day, target_month, target_year):

        self.logger.info(
            f"Selecting date: {target_day}-{target_month}-{target_year} in date picker 2"
        )

        self.click(HomePageLocators.DATE_PICKER_2_LOCATOR)

        month_mapping = {
            "jan": "Jan", "january": "Jan",
            "feb": "Feb", "february": "Feb",
            "mar": "Mar", "march": "Mar",
            "apr": "Apr", "april": "Apr",
            "may": "May",
            "jun": "Jun", "june": "Jun",
            "jul": "Jul", "july": "Jul",
            "aug": "Aug", "august": "Aug",
            "sep": "Sep", "september": "Sep",
            "oct": "Oct", "october": "Oct",
            "nov": "Nov", "november": "Nov",
            "dec": "Dec", "december": "Dec",
        }

        normalized_month = month_mapping.get(
            str(target_month).strip().lower(),
            str(target_month).strip()
        )

        target_year = str(target_year).strip()
        target_day = str(target_day).strip()

        self.find_visible_element(HomePageLocators.DATE_PICKER_2_YEAR_LOCATOR)

        month_order = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]

        while True:

            displayed_year = self.get_selected_option(HomePageLocators.DATE_PICKER_2_YEAR_LOCATOR)

            displayed_month = self.get_selected_option(HomePageLocators.DATE_PICKER_2_MONTH_LOCATOR)

            if displayed_month == normalized_month and displayed_year == target_year:
                break

            if int(displayed_year) > int(target_year):
                self.click(HomePageLocators.DATE_PICKER_2_PREV_LOCATOR)

            elif int(displayed_year) < int(target_year):
                self.click(HomePageLocators.DATE_PICKER_2_NEXT_LOCATOR)

            else:
                if month_order.index(displayed_month) > month_order.index(normalized_month):
                    self.click(HomePageLocators.DATE_PICKER_2_PREV_LOCATOR)
                else:
                    self.click(HomePageLocators.DATE_PICKER_2_NEXT_LOCATOR)

        all_dates = self.find_visible_elements(HomePageLocators.DATE_PICKER_2_ALL_DATES_LOCATOR)

        day_found = False

        target_day_int = int(target_day)

        for date in all_dates:

            date_text = date.text.strip()

            if not date_text:
                continue

            if int(date_text) == target_day_int:
                self.logger.info(f"Clicking day: {date_text}")
                self.click(date)
                day_found = True
                break

        if not day_found:
            raise ValueError(f"Day '{target_day}' not found in displayed calendar")

        selected_value = self.get_attribute(HomePageLocators.DATE_PICKER_2_LOCATOR,"value")

        self.logger.info(f"Date selected successfully: {selected_value}")

        return selected_value

    def date_picker3(self, from_date, to_date):
        self.logger.info(f"Entering date range: {from_date} -> {to_date}")
        start_element = self.find_visible_element(HomePageLocators.START_DATE_LOCATOR)
        end_element = self.find_visible_element(HomePageLocators.END_DATE_LOCATOR)
        start_element.clear()
        start_element.send_keys(from_date)
        self.press_tab(HomePageLocators.START_DATE_LOCATOR)
        end_element.clear()
        end_element.send_keys(to_date)
        self.press_tab(HomePageLocators.END_DATE_LOCATOR)
        self.click(HomePageLocators.SUBMIT_BUTTON_LOCATOR)
        result_text = self.get_text(HomePageLocators.RESULT_LOCATOR)
        self.logger.info(f"Date range result: {result_text}")
        return result_text

    # ===== File Upload =====
    def upload_single_file(self, file_path):
        self.logger.info(f"Uploading single file: {file_path}")
        element = self.find_present_element(HomePageLocators.SINGLE_FILE_INPUT_LOCATOR)
        self.actions.move_to_element(element).perform()
        self.upload_file(HomePageLocators.SINGLE_FILE_INPUT_LOCATOR, file_path)
        return True

    def upload_multiple_files(self, file_paths):
        self.logger.info(f"Uploading multiple files: {file_paths}")
        element = self.find_present_element(HomePageLocators.MULTIPLE_FILES_INPUT_LOCATOR)
        self.actions.move_to_element(element).perform()
        self.upload_files(HomePageLocators.MULTIPLE_FILES_INPUT_LOCATOR, file_paths)
        return True

    # ===== Static Web Table =====
    def get_book_table_headers(self):
        self.logger.info("Getting book table headers")
        self.scroll_to_web_element(HomePageLocators.STATIC_WEB_TABLE_LOCATOR)
        headers = self.get_static_table_headers(HomePageLocators.STATIC_WEB_TABLE_COLOUMNS_LOCATOR)
        self.logger.info(f"Book table headers: {headers}")
        return headers

    def get_book_table_records(self):
        self.logger.info("Getting book table records")
        self.scroll_to_web_element(HomePageLocators.STATIC_WEB_TABLE_LOCATOR)
        table_data = self.get_static_table_data(HomePageLocators.STATIC_WEB_TABLE_LOCATOR)
        records = []
        for values in table_data:
            if len(values) < 4:
                continue
            record = {}
            record["BookName"] = values[0]
            record["Author"] = values[1]
            record["Subject"] = values[2]
            record["Price"] = values[3]
            records.append(record)
        self.logger.info(f"Extracted {len(records)} book records")
        return records

    def get_book_table_rows_text(self):
        self.logger.info("Getting book table rows text")
        self.scroll_to_web_element(HomePageLocators.STATIC_WEB_TABLE_LOCATOR)
        table_data = self.get_static_table_data(HomePageLocators.STATIC_WEB_TABLE_LOCATOR)
        row_texts = []
        for row in table_data:
            if not row:
                continue
            row_text = " | ".join(row)
            row_texts.append(row_text)
        self.logger.info(f"Collected {len(row_texts)} row text entries")
        return row_texts

    def get_book_table_summary(self):
        self.logger.info("Getting book table summary")
        self.scroll_to_web_element(HomePageLocators.STATIC_WEB_TABLE_LOCATOR)
        table_data = self.get_static_table_data(HomePageLocators.STATIC_WEB_TABLE_LOCATOR)
        headers = self.get_book_table_headers()
        records = self.get_book_table_records()
        summary = {}
        summary["total_rows"] = len(table_data)
        summary["total_columns"] = len(headers)
        summary["headers"] = headers
        summary["records"] = records
        self.logger.info(f"Book table summary: rows={summary['total_rows']}, cols={summary['total_columns']}")
        return summary
    
    # ===== Dynamic Web Table =====
    def get_dynamic_table_headers_home(self):
        self.logger.info("Fetching dynamic table headers from homepage")
        self.scroll_to_web_element(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        headers = self.get_dynamic_table_headers(HomePageLocators.DYNAMIC_WEB_TABLE_COLOUMNS_LOCATOR)
        self.logger.info(f"Dynamic table headers: {headers}")
        return headers


    def get_dynamic_table_data_home(self):
        self.logger.info("Fetching dynamic table data from homepage")
        self.scroll_to_web_element(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        data = self.get_dynamic_table_data(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        self.logger.info(f"Fetched {len(data)} rows from dynamic table")
        return data


    def get_dynamic_table_row_count_home(self):
        self.logger.info("Getting dynamic table row count from homepage")
        self.scroll_to_web_element(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        row_count = self.get_dynamic_table_row_count(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        self.logger.info(f"Dynamic table row count: {row_count}")
        return row_count


    def get_dynamic_table_column_count_home(self):
        self.logger.info("Getting dynamic table column count from homepage")
        self.scroll_to_web_element(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        column_count = self.get_dynamic_table_column_count(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        self.logger.info(f"Dynamic table column count: {column_count}")
        return column_count


    def get_dynamic_cell_value_home(self, row_index, column_index):
        self.logger.info(f"Getting cell value at row {row_index}, column {column_index}")
        self.scroll_to_web_element(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        value = self.get_dynamic_cell_value(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR, row_index, column_index)
        self.logger.info(f"Cell value: {value}")
        return value


    def get_dynamic_column_values_home(self, column_index):
        self.logger.info(f"Getting all values from column {column_index} of dynamic table")
        self.scroll_to_web_element(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
        values = self.get_dynamic_column_values(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR, column_index)
        self.logger.info(f"Fetched {len(values)} values from column {column_index}")
        return values


    def get_dynamic_table_summary_home(self):
        self.logger.info("Fetching dynamic table summary from homepage")
        self.scroll_to_web_element(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)

        try:
            headers = self.get_dynamic_table_headers(HomePageLocators.DYNAMIC_WEB_TABLE_COLOUMNS_LOCATOR)
            if not headers:
                self.logger.warning("No headers found in dynamic table")

            table_data = self.get_dynamic_table_data(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
            if not table_data:
                self.logger.warning("No data found in dynamic table")

            total_rows = self.get_dynamic_table_row_count(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)
            total_columns = self.get_dynamic_table_column_count(HomePageLocators.DYNAMIC_WEB_TABLE_LOCATOR)

            records = []

            for row_values in table_data:
                if not row_values:
                    continue

                record = {}

                for col_index in range(len(headers)):
                    if col_index < len(row_values):
                        record[headers[col_index]] = row_values[col_index]
                    else:
                        record[headers[col_index]] = ""
                records.append(record)

            summary = {}

            summary["total_rows"] = total_rows
            summary["total_columns"] = total_columns
            summary["headers"] = headers
            summary["records"] = records

            self.logger.info(
                f"Dynamic table summary: rows={total_rows}, columns={total_columns}, records_collected={len(records)}")

            return summary

        except Exception as e:
            self.logger.error(f"Error while fetching dynamic table summary: {e}")
            raise

    # ===== Display Section =====
    def get_display_values_text(self):
        self.logger.info("Getting displayed values from the display section")
        elements = self.find_present_elements(HomePageLocators.DISPLAY_VALUES_LOCATOR)

        texts = []

        for element in elements:
            text = element.text.strip()
            if text:
                texts.append(text)

        self.logger.info(f"Fetched display values: {texts}")

        return texts
    
   # ===== Pagination Web Table =====
    def get_pagination_table_headers(self):
        self.logger.info("Getting pagination table headers")
        self.scroll_to_web_element(HomePageLocators.PAGINATION_TABLE_LOCATOR)
        headers = self.get_dynamic_table_headers(HomePageLocators.PAGINATION_COLUMNS_LOCATOR)
        self.logger.info(f"Pagination headers: {headers}")
        return headers

    def get_total_pages(self):
        self.logger.info("Getting total pagination pages")
        pages = self.find_visible_elements(HomePageLocators.PAGINATION_PAGES_LOCATOR)
        total_pages = len(pages)
        self.logger.info(f"Total pages: {total_pages}")
        return total_pages

    def click_page(self, page_number):
        self.logger.info(f"Clicking pagination page: {page_number}")
        pages = self.find_visible_elements(HomePageLocators.PAGINATION_PAGES_LOCATOR)
        pages[page_number - 1].click()
        self.sleep(1)

    def get_pagination_table_data(self):
        self.logger.info("Getting all pagination table data")
        self.scroll_to_web_element(HomePageLocators.PAGINATION_TABLE_LOCATOR)
        total_pages = self.get_total_pages()

        all_records = []

        headers = self.get_pagination_table_headers()

        for page in range(1, total_pages + 1):

            self.logger.info(f"Reading page {page}")

            self.click_page(page)

            rows = self.find_visible_elements(HomePageLocators.PAGINATION_ROWS_LOCATOR)

            for row in rows:

                columns = row.find_elements("tag name", "td")

                if len(columns) < 4:
                    continue

                record = {}

                record["ID"] = columns[0].text
                record["Name"] = columns[1].text
                record["Price"] = columns[2].text

                checkbox = columns[3].find_element("tag name", "input")
                record["Checkbox_Selected"] = checkbox.is_selected()

                all_records.append(record)

        self.logger.info(f"Collected {len(all_records)} pagination records")

        return all_records

    def select_product_by_name(self, product_name):
        self.logger.info(f"Selecting product: {product_name}")
        self.scroll_to_web_element(HomePageLocators.PAGINATION_TABLE_LOCATOR)

        total_pages = self.get_total_pages()

        for page in range(1, total_pages + 1):

            self.click_page(page)

            rows = self.find_visible_elements(HomePageLocators.PAGINATION_ROWS_LOCATOR)

            for row in rows:

                columns = row.find_elements("tag name", "td")

                name = columns[1].text.strip()

                if name.lower() == product_name.lower():

                    checkbox = columns[3].find_element("tag name", "input")

                    if not checkbox.is_selected():
                        checkbox.click()

                    self.logger.info(f"{product_name} selected on page {page}")

                    return True

        self.logger.warning(f"{product_name} not found")

        return False

    def get_pagination_table_summary(self):

        self.logger.info("Getting pagination table summary")

        headers = self.get_pagination_table_headers()

        data = self.get_pagination_table_data()

        summary = {}

        summary["total_pages"] = self.get_total_pages()
        summary["total_rows"] = len(data)
        summary["headers"] = headers
        summary["records"] = data

        self.logger.info(f"Pagination summary: pages={summary['total_pages']}, rows={summary['total_rows']}")

        return summary

    # ===== Sliders =====
    def set_price_slider(self, target_min_price, target_max_price):

        self.logger.info(f"Setting slider price range: ${target_min_price} - ${target_max_price}")

        self.scroll_to_web_element(HomePageLocators.SLIDER_RANGE_LOCATOR)

        self.sleep(1)

        slider_min = 0
        slider_max = 500
        step_pixels = 5

        self.logger.info(f"Slider range: ${slider_min} - ${slider_max}")

        # Move Min Handle
        for _ in range(100):

            price_text = self.find_present_element(HomePageLocators.SLIDER_PRICE_TEXT_LOCATOR).get_attribute("value")

            prices = price_text.replace("$", "").strip()
            current_min, current_max = prices.split("-")

            current_min = int(current_min.strip())

            if current_min == target_min_price:
                break

            if current_min < target_min_price:
                self.drag_by_offset(HomePageLocators.SLIDER_INITIAL_HANDLE_LOCATOR, step_pixels)
            else:
                self.drag_by_offset(HomePageLocators.SLIDER_INITIAL_HANDLE_LOCATOR, -step_pixels)

        self.sleep(1)

        # Move Max Handle
        for _ in range(100):

            price_text = self.find_present_element(HomePageLocators.SLIDER_PRICE_TEXT_LOCATOR).get_attribute("value")

            prices = price_text.replace("$", "").strip()
            current_min, current_max = prices.split("-")

            current_max = int(current_max.strip())

            if current_max == target_max_price:
                break

            if current_max < target_max_price:
                self.drag_by_offset(HomePageLocators.SLIDER_FINAL_HANDLE_LOCATOR, step_pixels)
            else:
                self.drag_by_offset(HomePageLocators.SLIDER_FINAL_HANDLE_LOCATOR, -step_pixels)

        self.sleep(1)

        price_text = self.find_present_element(HomePageLocators.SLIDER_PRICE_TEXT_LOCATOR).get_attribute("value")

        prices = price_text.replace("$", "").strip()
        min_price, max_price = prices.split("-")

        min_price = int(min_price.strip())
        max_price = int(max_price.strip())

        self.logger.info(f"Updated slider: ${min_price} - ${max_price}")

        return min_price, max_price


    def reset_price_slider(self):

        self.logger.info("Resetting slider to default range: $75 - $300")

        return self.set_price_slider(75, 300)
    

    def click_broken_links_and_capture_titles(self):

        self.logger.info("Started broken links validation (UI + status code check)")

        results = []

        links = self.find_visible_elements(HomePageLocators.BROKEN_LINKS_LOCATOR)
        self.logger.info(f"Total broken links found: {len(links)}")

        for i in range(len(links)):

            links = self.find_visible_elements(HomePageLocators.BROKEN_LINKS_LOCATOR)
            link = links[i]

            url = link.get_attribute("href")
            self.logger.info(f"[{i}] Processing URL: {url}")

            status_code = None

            # STATUS CODE CHECK 
            try:
                response = requests.get(url, allow_redirects=True, timeout=10)
                status_code = response.status_code
                self.logger.info(f"[{i}] Status Code: {status_code}")

            except Exception as e:
                self.logger.error(f"[{i}] Status code check failed: {e}")

            # UI CLICK CHECK 
            try:
                link.click()

                title = self.get_title()
                current_url = self.get_current_url()

                self.logger.info(f"[{i}] Opened page title: {title}")

                results.append({
                    "url": url,
                    "status_code": status_code,
                    "title": title,
                    "final_url": current_url
                })

            except Exception as e:
                self.logger.error(f"[{i}] UI navigation failed: {url} | Error: {e}")

                results.append({
                    "url": url,
                    "status_code": status_code,
                    "title": None,
                    "final_url": None,
                    "error": str(e)
                })

            finally:
                self.go_back()
                self.logger.info("Returned to main page")

        self.logger.info(f"Completed broken link validation. Total: {len(results)}")

        return results
    
    # ===== SVG Handling =====
    def handle_svg_icons(self):
        self.logger.info("Handling SVG icons")

        svg_map = {
            "red": HomePageLocators.RED_SVG_LOCATOR,
            "green": HomePageLocators.GREEN_SVG_LOCATOR,
            "blue": HomePageLocators.BLUE_SVG_LOCATOR
        }

        results = {}

        for color, locator in svg_map.items():
            if self.is_visible(locator):
                self.logger.info(f"Clicking {color.upper()} SVG icon")
                self.click_svg_icon(locator)
                results[color] = self.get_svg_value(locator)
            else:
                results[color] = None

        return results["red"], results["green"], results["blue"]
    
    # ===== Shadow Dom Handling =====
    def get_shadow_info_text(self):
        self.logger.info("Getting text from shadow info")

        element = self.find_shadow_element(HomePageLocators.SHADOW_INFO)

        text = element.text.strip()

        self.logger.info(f"Shadow info text: {text}")

        return text
    
    def get_nested_shadow_text(self):
        self.logger.info("Getting text from nested shadow DOM")

        element = self.find_shadow_element(HomePageLocators.SHADOW_NESTED_TEXT)

        text = element.text.strip()

        self.logger.info(f"Nested shadow text: {text}")

        return text
    
    def click_shadow_link(self):
        self.logger.info("Clicking shadow link")

        element = self.find_shadow_element(HomePageLocators.SHADOW_LINK)
        self.click_with_fallback(element)

        self.sleep(1)

        title = self.get_title()

        self.sleep(1)
        self.go_back()

        self.logger.info(f"Shadow link opened title: {title}")

        return title
    
    def enter_shadow_text(self, text):
        self.logger.info(f"Entering text into shadow textbox: {text}")

        element = self.find_shadow_element(HomePageLocators.SHADOW_TEXTBOX)

        element.clear()
        element.send_keys(text)

        value = element.get_attribute("value")

        self.logger.info(f"Entered value: {value}")

        return value

    def click_shadow_checkbox(self):
        self.logger.info("Clicking shadow checkbox")

        element = self.find_shadow_element(HomePageLocators.SHADOW_CHECKBOX)

        if not element.is_selected():
            element.click()

        state = element.is_selected()

        self.logger.info(f"Checkbox selected: {state}")

        return state
    
    def upload_shadow_file(self, file_path):
        self.logger.info(f"Uploading file in shadow DOM: {file_path}")

        element = self.find_shadow_element(HomePageLocators.SHADOW_FILE_UPLOAD)

        element.send_keys(file_path)

        self.logger.info("File uploaded successfully in shadow DOM")

        return True