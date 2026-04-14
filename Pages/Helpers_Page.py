from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from Pages.Base_Page import BasePage
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC


class HelpersPage(BasePage):

    # ===== Select Dropdown =====
    def select_by_text(self, locator, text):
        self.logger.info(f"Selecting '{text}' from dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))
        dropdown.select_by_visible_text(text)

    def select_by_value(self, locator, value):
        self.logger.info(f"Selecting value '{value}' from dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))
        dropdown.select_by_value(value)

    def select_by_index(self, locator, index):
        self.logger.info(f"Selecting index '{index}' from dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))
        dropdown.select_by_index(index)

    def get_selected_option(self, locator):
        self.logger.info(f"Getting selected option from dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))
        return dropdown.first_selected_option.text

    def get_dropdown_count(self, locator):
        self.logger.info(f"Getting dropdown count: {locator}")
        dropdown = Select(self.find_present_element(locator))
        return len(dropdown.options)

    def get_dropdown_options(self, locator):
        self.logger.info(f"Getting dropdown options: {locator}")
        dropdown = Select(self.find_present_element(locator))
        return [option.text for option in dropdown.options]

    def get_all_selected_options(self, locator):
        self.logger.info(f"Getting all selected options: {locator}")
        dropdown = Select(self.find_present_element(locator))
        return [option.text for option in dropdown.all_selected_options]

    def select_all_options(self, locator):
        self.logger.info(f"Selecting all options from dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))

        if not dropdown.is_multiple:
            raise ValueError("Dropdown is not multi-select")

        selected = []

        for option in dropdown.options:
            dropdown.select_by_visible_text(option.text)
            selected.append(option.text)

        return selected

    def is_multi_select(self, locator):
        self.logger.info(f"Checking multi-select dropdown: {locator}")
        element = self.find_present_element(locator)
        dropdown = Select(element)
        return dropdown.is_multiple

    def deselect_by_text(self, locator, text):
        self.logger.info(f"Deselecting '{text}' from dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))

        if dropdown.is_multiple:
            dropdown.deselect_by_visible_text(text)

    def deselect_by_value(self, locator, value):
        self.logger.info(f"Deselecting value '{value}' from dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))

        if dropdown.is_multiple:
            dropdown.deselect_by_value(value)

    def deselect_by_index(self, locator, index):
        self.logger.info(f"Deselecting index '{index}' from dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))

        if dropdown.is_multiple:
            dropdown.deselect_by_index(index)

    def deselect_all_options(self, locator):
        self.logger.info(f"Deselecting all options: {locator}")
        dropdown = Select(self.find_present_element(locator))

        if dropdown.is_multiple:
            dropdown.deselect_all()

    def is_option_present(self, locator, text):
        self.logger.info(f"Checking option '{text}' in dropdown: {locator}")
        dropdown = Select(self.find_present_element(locator))

        return any(option.text.lower() == text.lower() for option in dropdown.options)

    # ===== Custom Dropdown =====
    def select_custom_dropdown(self, dropdown_locator, options_locator, text):
        self.logger.info(f"Selecting '{text}' from custom dropdown")

        self.click(dropdown_locator)

        options = self.find_visible_elements(options_locator)

        for option in options:
            if option.text.strip().lower() == text.lower():
                option.click()
                return

        raise ValueError(f"Option '{text}' not found")

    # ===== Bootstrap Dropdown =====
    def select_bootstrap_dropdown(self, dropdown_locator, options_locator, text):
        self.logger.info(f"Selecting '{text}' from bootstrap dropdown")

        self.click(dropdown_locator)

        options = self.find_visible_elements(options_locator)

        for option in options:
            if text.lower() in option.text.lower():
                option.click()
                return

        raise ValueError(f"{text} not found in bootstrap dropdown")

    # ===== Auto Suggestion Dropdown =====
    def select_auto_suggestion(self, input_locator, suggestions_locator, text):
        self.logger.info(f"Selecting auto suggestion '{text}'")

        self.clear(input_locator)
        self.send_keys(input_locator, text)

        suggestions = self.find_visible_elements(suggestions_locator)

        for suggestion in suggestions:
            if text.lower() in suggestion.text.lower():
                suggestion.click()
                return suggestion.text

        raise ValueError("Suggestion not found")

    # ===== Hidden Dropdown =====
    def select_hidden_dropdown(self, dropdown_locator, options_locator, text):
        self.logger.info(f"Selecting '{text}' from hidden dropdown")

        self.scroll_to_element(dropdown_locator)
        self.click(dropdown_locator)

        options = self.find_visible_elements(options_locator)

        for option in options:
            if option.text.strip() == text:
                self.scroll_to_element(option)
                option.click()
                return

        raise ValueError("Option not found in hidden dropdown")

    # ===== Static Web Table =====
    def get_static_table_data(self, table_locator):
        self.logger.info(f"Fetching static table data from: {table_locator}")

        table = self.wait.until(EC.presence_of_element_located(table_locator))
        rows = table.find_elements(By.XPATH, ".//tr[td]")

        table_data = []

        for row in rows:
            cols = row.find_elements(By.TAG_NAME, "td")
            row_data = [col.text.strip() for col in cols]

            if row_data:
                table_data.append(row_data)

        self.logger.info(f"Total rows fetched: {len(table_data)}")
        return table_data

    def get_static_table_headers(self, header_locator):
        self.logger.info(f"Fetching static table headers from: {header_locator}")

        columns = self.find_present_elements(header_locator)

        headers = [column.text.strip() for column in columns if column.text.strip()]

        self.logger.info(f"Total headers fetched: {len(headers)}")
        return headers

    def get_table_row_count(self, table_locator):
        self.logger.info(f"Getting row count from table: {table_locator}")

        table = self.find_present_element(table_locator)
        rows = table.find_elements(By.XPATH, ".//tr[td]")

        row_count = len(rows)

        self.logger.info(f"Row count: {row_count}")
        return row_count

    def get_table_column_count(self, table_locator):
        self.logger.info(f"Getting column count from table: {table_locator}")

        table = self.find_present_element(table_locator)

        header_cols = table.find_elements(By.XPATH, ".//tr[1]/th")

        if header_cols:
            column_count = len(header_cols)
        else:
            first_row_cols = table.find_elements(By.XPATH, ".//tr[1]/td")
            column_count = len(first_row_cols)

        self.logger.info(f"Column count: {column_count}")
        return column_count

    def get_cell_value(self, table_locator, row, column):
        self.logger.info(
            f"Getting cell value from table: {table_locator}, row: {row}, column: {column}"
        )

        table = self.find_present_element(table_locator)
        rows = table.find_elements(By.XPATH, ".//tr[td]")

        if row >= len(rows):
            self.logger.error("Row index out of range")
            raise ValueError("Row index out of range")

        cols = rows[row].find_elements(By.TAG_NAME, "td")

        if column >= len(cols):
            self.logger.error("Column index out of range")
            raise ValueError("Column index out of range")

        value = cols[column].text.strip()

        self.logger.info(f"Cell value: {value}")
        return value

    def get_column_values(self, table_locator, column_index):
        self.logger.info(
            f"Getting column values from table: {table_locator}, column: {column_index}"
        )

        table = self.find_present_element(table_locator)
        rows = table.find_elements(By.XPATH, ".//tr[td]")

        values = []

        for row in rows:
            cols = row.find_elements(By.TAG_NAME, "td")

            if column_index < len(cols):
                values.append(cols[column_index].text.strip())

        self.logger.info(f"Total values fetched: {len(values)}")
        return values

    # ===== Dynamic Table =====
    def get_all_rows_dynamic(self, table_locator):
        self.logger.info(f"Getting all rows dynamically: {table_locator}")

        table = self.find_present_element(table_locator)
        rows = table.find_elements(By.XPATH, ".//tr")

        self.logger.info(f"Total rows found: {len(rows)}")
        return rows

    def get_dynamic_table_headers(self, headers_locator):
        self.logger.info(f"Fetching dynamic table headers from: {headers_locator}")

        headers = self.find_present_elements(headers_locator)

        header_texts = [
            header.text.strip()
            for header in headers
            if header.text.strip()
        ]

        self.logger.info(f"Total headers fetched: {len(header_texts)}")
        return header_texts

    def get_dynamic_table_data(self, table_locator):
        self.logger.info(f"Fetching dynamic table data from: {table_locator}")

        table = self.find_present_element(table_locator)
        rows = table.find_elements(By.XPATH, ".//tr[td]")

        table_data = []

        for row in rows:
            cols = row.find_elements(By.TAG_NAME, "td")
            row_data = [col.text.strip() for col in cols]

            if row_data:
                table_data.append(row_data)

        self.logger.info(f"Total dynamic rows fetched: {len(table_data)}")
        return table_data

    def get_dynamic_table_row_count(self, table_locator):
        self.logger.info(f"Getting dynamic table row count: {table_locator}")

        table = self.find_present_element(table_locator)
        rows = table.find_elements(By.XPATH, ".//tr[td]")

        row_count = len(rows)

        self.logger.info(f"Dynamic table row count: {row_count}")
        return row_count

    def get_dynamic_table_column_count(self, table_locator):
        self.logger.info(f"Getting dynamic table column count: {table_locator}")

        table = self.find_present_element(table_locator)

        header_cols = table.find_elements(By.XPATH, ".//tr[1]/th")

        if header_cols:
            column_count = len(header_cols)
        else:
            first_row_cols = table.find_elements(By.XPATH, ".//tr[1]/td")
            column_count = len(first_row_cols)

        self.logger.info(f"Dynamic table column count: {column_count}")
        return column_count

    def get_dynamic_cell_value(self, table_locator, row_index, column_index):
        self.logger.info(
            f"Getting dynamic cell value from {table_locator}, row: {row_index}, column: {column_index}"
        )

        table = self.find_present_element(table_locator)
        rows = table.find_elements(By.XPATH, ".//tr[td]")

        if row_index >= len(rows):
            self.logger.error("Row index out of range")
            raise ValueError("Row index out of range")

        cols = rows[row_index].find_elements(By.TAG_NAME, "td")

        if column_index >= len(cols):
            self.logger.error("Column index out of range")
            raise ValueError("Column index out of range")

        value = cols[column_index].text.strip()

        self.logger.info(f"Dynamic cell value: {value}")
        return value

    def get_dynamic_column_values(self, table_locator, column_index):
        self.logger.info(
            f"Getting dynamic column values from {table_locator}, column: {column_index}"
        )

        table = self.find_present_element(table_locator)
        rows = table.find_elements(By.XPATH, ".//tr[td]")

        values = []

        for row in rows:
            cols = row.find_elements(By.TAG_NAME, "td")

            if column_index < len(cols):
                values.append(cols[column_index].text.strip())

        self.logger.info(f"Total values fetched from dynamic column: {len(values)}")
        return values

    # ===== Pagination =====
    def click_next_page(self, next_button_locator):
        self.logger.info(f"Clicking next page: {next_button_locator}")

        try:
            next_button = self.find_clickable_element(next_button_locator)

            if not next_button.is_enabled():
                self.logger.info("Next button disabled. Last page reached.")
                return False

            next_button.click()
            self.sleep(1)

            return True

        except TimeoutException:
            self.logger.warning("Next button not found")
            return False

    def click_previous_page(self, prev_button_locator):
        self.logger.info(f"Clicking previous page: {prev_button_locator}")

        try:
            prev_button = self.find_clickable_element(prev_button_locator)

            if not prev_button.is_enabled():
                self.logger.info("Previous button disabled.")
                return False

            prev_button.click()
            self.sleep(1)

            return True

        except TimeoutException:
            self.logger.warning("Previous button not found")
            return False

    def go_to_page(self, page_locator, page_number):
        self.logger.info(f"Navigating to page: {page_number}")

        pages = self.find_present_elements(page_locator)

        if page_number > len(pages):
            raise ValueError("Page number out of range")

        pages[page_number - 1].click()
        self.sleep(1)

        self.logger.info(f"Moved to page {page_number}")

    def get_total_pages(self, pages_locator):
        self.logger.info(f"Getting total pages from: {pages_locator}")

        pages = self.find_present_elements(pages_locator)

        total_pages = len(pages)

        self.logger.info(f"Total pages: {total_pages}")

        return total_pages

    def get_current_page(self, active_page_locator):
        self.logger.info("Getting current page")

        active_page = self.find_present_element(active_page_locator)

        current_page = active_page.text.strip()

        self.logger.info(f"Current page: {current_page}")

        return current_page

    def is_last_page(self, next_button_locator):
        self.logger.info("Checking if last page")

        next_button = self.find_present_element(next_button_locator)

        return not next_button.is_enabled()

    def get_all_rows_paginated(self, table_locator, next_button_locator):
        self.logger.info("Fetching all rows from paginated table")

        all_rows = []

        while True:
            rows = self.get_all_rows_dynamic(table_locator)
            all_rows.extend(rows)

            if not self.click_next_page(next_button_locator):
                break

        self.logger.info(f"Total rows collected: {len(all_rows)}")

        return all_rows

    def get_all_data_paginated(self, table_locator, next_button_locator):
        self.logger.info("Fetching all table data from paginated table")

        all_data = []

        while True:
            page_data = self.get_dynamic_table_data(table_locator)
            all_data.extend(page_data)

            if not self.click_next_page(next_button_locator):
                break

        self.logger.info(f"Total rows fetched: {len(all_data)}")

        return all_data

    def find_row_paginated(self, table_locator, next_button_locator, condition_func):
        self.logger.info("Searching row in paginated table")

        while True:
            rows = self.get_all_rows_dynamic(table_locator)

            for row in rows:
                if condition_func(row):
                    self.logger.info("Row found")
                    return row

            if not self.click_next_page(next_button_locator):
                break

        self.logger.info("Row not found")

        return None

    def find_cell_value_paginated(
        self,
        table_locator,
        next_button_locator,
        column_index,
        value
    ):
        self.logger.info(
            f"Searching value '{value}' in column {column_index}"
        )

        while True:
            data = self.get_dynamic_table_data(table_locator)

            for row in data:
                if column_index < len(row) and row[column_index] == value:
                    self.logger.info("Value found")
                    return row

            if not self.click_next_page(next_button_locator):
                break

        self.logger.info("Value not found")

        return None

    def get_column_values_paginated(
        self,
        table_locator,
        next_button_locator,
        column_index
    ):
        self.logger.info(
            f"Fetching column {column_index} values from paginated table"
        )

        all_values = []

        while True:
            data = self.get_dynamic_table_data(table_locator)

            for row in data:
                if column_index < len(row):
                    all_values.append(row[column_index])

            if not self.click_next_page(next_button_locator):
                break

        self.logger.info(f"Total values fetched: {len(all_values)}")

        return all_values

    def get_row_count_paginated(self, table_locator, next_button_locator):
        self.logger.info("Counting rows in paginated table")

        total_rows = 0

        while True:
            page_rows = self.get_dynamic_table_row_count(table_locator)
            total_rows += page_rows

            if not self.click_next_page(next_button_locator):
                break

        self.logger.info(f"Total rows: {total_rows}")

        return total_rows
    

    


