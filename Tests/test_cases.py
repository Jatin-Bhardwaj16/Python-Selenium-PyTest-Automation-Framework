import pytest
from utils.logger import get_logger

logger = get_logger("TestHomePage")


# ===== Page Validation =====
@pytest.mark.smoke
def test_current_url(home_page):
    logger.info("Running test_current_url")
    assert "testautomationpractice" in home_page.get_current_url()


@pytest.mark.smoke
def test_web_title(home_page):
    logger.info("Running test_web_title")
    assert "Automation Testing Practice" in home_page.get_title()


@pytest.mark.smoke
def test_page_sub_title(home_page):
    logger.info("Running test_page_sub_title")
    assert "Selenium" in home_page.get_sub_title()


# ===== Form Tests =====
@pytest.mark.form
@pytest.mark.parametrize(
    "enter_method, get_method, value",
    [
        ("enter_name", "get_name", "John Wick"),
        ("enter_email", "get_email", "john@example.com"),
        ("enter_phone", "get_phone", "1234567890"),
        ("enter_address", "get_address", "123 Main St"),
    ],
    ids=["Name", "Email", "Phone", "Address"]
)
def test_form_fields(home_page, enter_method, get_method, value):
    logger.info(f"Running test_form_fields for {enter_method} with value: {value}")
    getattr(home_page, enter_method)(value)
    actual = getattr(home_page, get_method)()
    logger.info(f"Expected: {value}, Actual: {actual}")
    assert actual == value


@pytest.mark.text_lables
def test_mobile_labels(home_page):

    home_page.logger.info("Test started: Mobile Labels validation")

    labels = home_page.get_mobile_labels()
    home_page.logger.info(f"Fetched labels: {labels}")

    expected_labels = ["Samsung", "Real Me", "Moto"]
    home_page.logger.info(f"Expected labels: {expected_labels}")

    assert labels == expected_labels, \
        home_page.logger.error(f"Mismatch found! Expected {expected_labels}, got {labels}")

    home_page.logger.info("Mobile labels test passed successfully")


# ===== Header Navigation Test =====
@pytest.mark.navigation
def test_header_links(home_page):
    logger.info("Running test_header_links")
    titles = home_page.get_header_titles()
    logger.info(f"Header titles collected: {titles}")
    assert len(titles) > 0
    assert all(title.strip() for title in titles)


# ===== Search Test =====
@pytest.mark.search
def test_search_functionality(home_page):
    logger.info("Running test_search_functionality")
    search_text = "selenium"
    logger.info(f"Searching for: {search_text}")
    value = home_page.search(search_text)
    results = home_page.get_search_results_titles()
    logger.info(f"Search results: {results}")
    assert value == search_text
    assert len(results) > 0
    assert any(search_text.lower() in title.lower() for title in results)


# ===== External Link Test =====
@pytest.mark.external
def test_more_link(home_page):
    logger.info("Running test_more_link")
    home_page.search("selenium")
    title = home_page.get_more_link_title()
    logger.info(f"More link title: {title}")
    assert title is not None
    assert "wikipedia" in title.lower()


# ===== Dynamic Button Test =====
@pytest.mark.dynamic_btn
def test_dynamic_button(home_page):
    logger.info("Running test_dynamic_button")
    initial, after_start, after_stop = home_page.dynamic_button()
    logger.info(f"Initial: {initial}, After Start: {after_start}, After Stop: {after_stop}")
    assert initial == "START"
    assert after_start == "STOP"
    assert after_stop == "START"


# ===== Alert Tests =====
@pytest.mark.accept_alert
def test_simple_alert(home_page):
    logger.info("Running test_simple_alert")
    alert_text = home_page.simple_accept_alert()
    logger.info(f"Simple alert text: {alert_text}")
    assert "alert box" in alert_text.lower()


@pytest.mark.confirmation_alert
def test_confirmation_alert(home_page):
    logger.info("Running test_confirmation_alert")
    alert_text = home_page.confirmation_alert()
    logger.info(f"Confirmation alert text: {alert_text}")
    assert "press a button" in alert_text.lower()


@pytest.mark.prompt_accept_alert
def test_prompt_alert(home_page):
    logger.info("Running test_prompt_alert")
    input_text = "Lord Voldemort"
    logger.info(f"Sending input to prompt alert: {input_text}")
    prompt_message = home_page.prompt_accept_alert(input_text)
    logger.info(f"Prompt alert message returned: {prompt_message}")
    assert "please enter your name" in prompt_message.lower()


# ===== Window Handling Test =====
@pytest.mark.new_tab
def test_new_tab(home_page):
    logger.info("Running test_new_tab")
    title = home_page.new_tab()
    logger.info(f"New tab title: {title}")
    assert title is not None
    assert "blog" in title.lower()


# ===== Pop-up Window Test =====
@pytest.mark.pop_up
def test_pop_up_window(home_page):
    logger.info("Running test_pop_up_window")
    titles = home_page.pop_up_window()
    logger.info(f"Popup window titles collected: {titles}")
    logger.info(f"Total popup windows handled: {len(titles)}")
    assert titles, "No popup windows opened"
    assert len(titles) == 2, f"Expected 2 popup windows, got {len(titles)}"
    assert any("selenium" in t.lower() for t in titles)
    assert any("playwright" in t.lower() for t in titles)


@pytest.mark.laptops
def test_laptop_links_open_in_new_tabs(home_page):

    titles = home_page.open_laptop_links_and_get_titles()

    assert len(titles) == 3

    assert len(set(titles)) == 3, "Duplicate tabs detected"

    expected_keywords = ["Laptop", "Computer", "Notebook"]
    assert any(
        any(keyword.lower() in title.lower() for keyword in expected_keywords)
        for title in titles
    )


# ===== Radio Buttons Test =====
@pytest.mark.radio
def test_radio_buttons_state(home_page):
    logger.info("Running test_radio_buttons_state")
    actual_values = home_page.click_all_radio_buttons()
    expected_values = ["male", "female"]
    logger.info(f"Selected radio values: {actual_values}")
    assert actual_values
    assert set(actual_values).issubset(set(expected_values))


# ===== Checkboxes Test =====
@pytest.mark.checkbox
def test_checkboxes(home_page):
    logger.info("Running test_checkboxes")
    values = home_page.check_boxes()
    logger.info(f"Checkbox values: {values}")
    assert values
    assert len(values) > 0


# ===== Select Dropdown Tests =====
@pytest.mark.select_dropdown
@pytest.mark.parametrize(
    "text, value, index, expected",
    [
        ("Canada", None, None, "Canada"),
        (None, "japan", None, "Japan"),
        (None, None, 5, None),
    ]
)
def test_country_dropdown(home_page, text, value, index, expected):
    logger.info("Running test_country_dropdown")
    logger.info(f"Parameters -> text: {text}, value: {value}, index: {index}")
    selected, options, multi = home_page.select_country_dropdown(
        text=text,
        value=value,
        index=index
    )
    logger.info(f"Selected: {selected}")
    logger.info(f"Options: {options}")
    logger.info(f"Multi-select: {multi}")
    if expected is not None:
        assert selected == expected
    assert len(options) > 0
    assert isinstance(options, list)
    assert isinstance(selected, str)


# ===== Colors Dropdown Tests =====
@pytest.mark.colors_dropdown
@pytest.mark.parametrize(
    "text, value, index, expected",
    [
        ("Red", None, None, "Red"),                
        (None, "blue", None, "Blue"),             
        (None, None, 2, "Green"),                  
        (["Red", "Blue"], None, None, ["Red", "Blue"]), 
    ],
    ids=["text_Red", "value_blue", "index_2", "multi_select"]
)
def test_colors_dropdown(home_page, text, value, index, expected):
    logger.info("Running test_colors_dropdown")
    selected, options, multi = home_page.colors(text=text, value=value, index=index)
    logger.info(f"Selected: {selected}")
    logger.info(f"Available Options: {options}")
    logger.info(f"Is Multi-Select: {multi}")
    expected_list = expected if isinstance(expected, list) else [expected]
    assert set(selected) == set(expected_list), f"Expected {expected_list}, but got {selected}"
    assert isinstance(options, list), "Dropdown options should be a list"
    assert len(options) > 0, "Dropdown should have at least one option"
    assert isinstance(multi, bool), "Multi-select flag should be boolean"


# ===== Sorted List Test =====
@pytest.mark.sorted_list
def test_sorted_list_dropdown(home_page):
    logger.info("Running test_sorted_list_dropdown")
    selected_options, after_deselect = home_page.sorted_list()
    logger.info(f"Selected animals: {selected_options}")
    logger.info(f"After deselect: {after_deselect}")
    expected_animals = ["Cat", "Dog", "Deer", "Lion"]
    assert selected_options, "No animals were selected"
    assert isinstance(selected_options, list)
    assert set(selected_options).issubset(set(expected_animals))
    assert after_deselect == [], "Dropdown not cleared after deselect"
    assert all(isinstance(animal, str) for animal in selected_options)
    logger.info("Sorted list dropdown test passed")


# ===== Scrolling Dropdown Test =====
@pytest.mark.scrolling_dropdown
@pytest.mark.parametrize(
    "item",
    ["Item 1", "Item 3", "Item 5"]
)
def test_scrolling_dropdown(home_page, item):

    logger.info(f"Running test_scrolling_dropdown for {item}")

    selected_item = home_page.select_scrolling_dropdown(item)

    logger.info(f"Selected item: {selected_item}")

    assert selected_item == item


# ===== Hover Test =====
@pytest.mark.hover
def test_hover_point_me_navigation(home_page):
    logger.info("Running test_hover_point_me_navigation")
    home_page.hover_point_me()
    current_url = home_page.get_current_url()
    logger.info(f"Current URL: {current_url}")
    assert "testautomationpractice" in current_url.lower()
    logger.info("Hover menu executed successfully")


# ===== Copy Paste Test =====
@pytest.mark.copy_paste
def test_copy_paste(home_page):
    logger.info("Running test_copy_paste")
    value = home_page.copy_paste_text()
    logger.info(f"Pasted value: {value}")
    assert value is not None
    assert value != ""


# ===== Double Click Test =====
@pytest.mark.doubleclick
def test_double_click(home_page):
    text = home_page.double_click_field1()
    assert text == "Hello World!", "Double click did not copy text to Field2"


# ===== Drag & Drop Test =====
@pytest.mark.drag_drop
def test_drag_and_drop(home_page):
    logger.info("Running test_drag_and_drop")
    target_text = home_page.drag_drop()
    logger.info(f"Target box text after drag-and-drop: '{target_text}'")
    assert target_text == "Dropped!", f"Expected 'Dropped!' but got '{target_text}'"


# ===== Date Picker Tests =====
@pytest.mark.date_picker1
@pytest.mark.flaky(reruns=2, reruns_delay=1)
@pytest.mark.parametrize("target_date, expected_value", [
    ("02/15/2026", "02/15/2026"),
    ("12/31/2025", "12/31/2025"),
    ("04/01/2026", "04/01/2026")
])
def test_date_picker1_sets_correct_date(home_page, target_date, expected_value):
    actual_value = home_page.date_picker1(target_date)
    assert actual_value == expected_value, f"Date Picker 1 value mismatch: expected '{expected_value}', got '{actual_value}'"


@pytest.mark.datepicker2
@pytest.mark.parametrize(
    "month,year,day,expected",
    [
        ("Jan", "2024", "15", "15/01/2024"),
        ("Feb", "2023", "10", "10/02/2023"),
        ("Mar", "2025", "21", "21/03/2025"),
    ]
)
def test_date_picker2(home_page, month, year, day, expected):
    selected_date = home_page.date_picker2(month, year, day)
    assert selected_date == expected


@pytest.mark.datepicker2_new
@pytest.mark.flaky(reruns=2, reruns_delay=1)
@pytest.mark.parametrize(
    "target_day,target_month,target_year,expected",
    [
        ("29", "Feb", "2024", "29/02/2024"),
        ("31", "Jan", "2025", "31/01/2025"),
        ("30", "Apr", "2026", "30/04/2026"),
        ("01", "Jan", "2023", "01/01/2023"),
        ("15", "Dec", "2025", "15/12/2025"),
    ]
)
def test_date_picker2_new_navigation(home_page, target_day, target_month, target_year, expected):

    selected_date = home_page.date_picker2_new(target_day, target_month, target_year)
    assert selected_date == expected, f"Date Picker 2 new selection mismatch: expected '{expected}', got '{selected_date}'"


@pytest.mark.date_picker3
@pytest.mark.flaky(reruns=2, reruns_delay=1)
@pytest.mark.parametrize(
    "from_date,to_date,expected_text",
    [
        ("01/04/2026", "05/04/2026", "You selected a range of 4 days."),
    ]
)
def test_date_picker3_range_selection(home_page, from_date, to_date, expected_text):
    result_text = home_page.date_picker3(from_date, to_date)
    assert result_text == expected_text


# ===== File Upload Tests =====
@pytest.mark.single_file_upload
def test_upload_single_file(home_page):
    logger.info("Running test_upload_single_file")
    file_path = "/Users/jatin.bhardwaj/Documents/New/Automation-Testing-Practice-Framework/File 1 .pdf"
    result = home_page.upload_single_file(file_path)
    logger.info(f"Single file upload result: {result}")
    assert result is True


@pytest.mark.multiple_files_upload
def test_upload_multiple_files(home_page):
    logger.info("Running test_upload_multiple_files")
    file_paths = [
        "/Users/jatin.bhardwaj/Documents/New/Automation-Testing-Practice-Framework/File 1 .pdf",
        "/Users/jatin.bhardwaj/Documents/New/Automation-Testing-Practice-Framework/File 2 .pdf"
    ]
    result = home_page.upload_multiple_files(file_paths)
    logger.info(f"Multiple files upload result: {result}")
    assert result is True


# ===== Static Web Table Tests =====
@pytest.mark.book_table
def test_book_table_headers(home_page):
    logger.info("Running test_book_table_headers")
    expected_headers = ["BookName", "Author", "Subject", "Price"]
    actual_headers = home_page.get_book_table_headers()
    logger.info(f"Actual book table headers: {actual_headers}")
    assert actual_headers == expected_headers


@pytest.mark.book_table
def test_book_table_records(home_page):
    logger.info("Running test_book_table_records")
    records = home_page.get_book_table_records()
    logger.info(f"Book table records: {records}")
    assert isinstance(records, list)
    assert len(records) > 0
    assert all(set(record.keys()) == {"BookName", "Author", "Subject", "Price"} for record in records)


@pytest.mark.book_table
def test_book_table_rows_text(home_page):
    logger.info("Running test_book_table_rows_text")
    row_texts = home_page.get_book_table_rows_text()
    logger.info(f"Book table row texts: {row_texts}")
    assert isinstance(row_texts, list)
    assert len(row_texts) > 0
    assert all(" | " in row_text for row_text in row_texts)


@pytest.mark.book_table
def test_book_table_summary(home_page):
    logger.info("Running test_book_table_summary")
    summary = home_page.get_book_table_summary()
    logger.info(f"Book table summary: {summary}")
    assert isinstance(summary, dict)
    assert "total_rows" in summary
    assert "total_columns" in summary
    assert "headers" in summary
    assert "records" in summary
    assert summary["total_columns"] == 4
    assert summary["total_rows"] > 0
    assert len(summary["headers"]) == 4
    assert len(summary["records"]) == summary["total_rows"]


# ===== Dynamic Web Table Tests =====
@pytest.mark.dynamic_table
def test_dynamic_table_headers(home_page):
    logger.info("Running test_dynamic_table_headers")
    headers = home_page.get_dynamic_table_headers_home()
    logger.info(f"Dynamic table headers: {headers}")
    assert isinstance(headers, list)
    assert len(headers) > 0
    assert all(isinstance(header, str) for header in headers)


@pytest.mark.dynamic_table
def test_dynamic_table_data(home_page):
    logger.info("Running test_dynamic_table_data")
    data = home_page.get_dynamic_table_data_home()
    logger.info(f"Dynamic table data rows: {len(data)}")
    assert isinstance(data, list)
    assert len(data) > 0
    assert all(isinstance(row, list) for row in data)
    if len(data) > 1:
        first_row_len = len(data[0])
        assert all(len(row) == first_row_len for row in data)


@pytest.mark.dynamic_table
def test_dynamic_table_row_count(home_page):
    logger.info("Running test_dynamic_table_row_count")
    row_count = home_page.get_dynamic_table_row_count_home()
    logger.info(f"Dynamic table row count: {row_count}")
    assert isinstance(row_count, int)
    assert row_count > 0


@pytest.mark.dynamic_table
def test_dynamic_table_column_count(home_page):
    logger.info("Running test_dynamic_table_column_count")
    column_count = home_page.get_dynamic_table_column_count_home()
    logger.info(f"Dynamic table column count: {column_count}")
    assert isinstance(column_count, int)
    assert column_count > 0


@pytest.mark.dynamic_table
@pytest.mark.parametrize("row_index, column_index", [
    (0, 0),
    (1, 0),
    (0, 1),
])
def test_dynamic_cell_value(home_page, row_index, column_index):
    logger.info(f"Running test_dynamic_cell_value for row {row_index}, column {column_index}")
    try:
        cell_value = home_page.get_dynamic_cell_value_home(row_index, column_index)
        logger.info(f"Cell value at ({row_index}, {column_index}): '{cell_value}'")
        assert isinstance(cell_value, str)
        assert cell_value is not None
    except ValueError as e:
        logger.warning(f"Cell value test failed for ({row_index}, {column_index}): {e}")
        assert "out of range" in str(e)


@pytest.mark.dynamic_table
@pytest.mark.parametrize("column_index", [0, 1, 2])
def test_dynamic_column_values(home_page, column_index):
    logger.info(f"Running test_dynamic_column_values for column {column_index}")
    try:
        column_values = home_page.get_dynamic_column_values_home(column_index)
        logger.info(f"Column {column_index} values: {column_values}")
        assert isinstance(column_values, list)
        assert len(column_values) > 0
        assert all(isinstance(value, str) for value in column_values)
    except ValueError as e:
        logger.warning(f"Column values test failed for column {column_index}: {e}")
        assert "out of range" in str(e)


@pytest.mark.dynamic_table
def test_dynamic_table_summary(home_page):
    logger.info("Running test_dynamic_table_summary")
    summary = home_page.get_dynamic_table_summary_home()
    logger.info(f"Dynamic table summary: {summary}")
    assert isinstance(summary, dict)
    assert "total_rows" in summary
    assert "total_columns" in summary
    assert "headers" in summary
    assert "records" in summary
    assert isinstance(summary["total_rows"], int)
    assert isinstance(summary["total_columns"], int)
    assert isinstance(summary["headers"], list)
    assert isinstance(summary["records"], list)
    assert summary["total_rows"] > 0
    assert summary["total_columns"] > 0
    assert len(summary["headers"]) == summary["total_columns"]
    assert len(summary["records"]) == summary["total_rows"]
    if summary["records"]:
        first_record = summary["records"][0]
        assert isinstance(first_record, dict)
        assert set(first_record.keys()) == set(summary["headers"])


@pytest.mark.dynamic_table
def test_dynamic_table_data_consistency(home_page):
    logger.info("Running test_dynamic_table_data_consistency")
    headers = home_page.get_dynamic_table_headers_home()
    data = home_page.get_dynamic_table_data_home()
    row_count = home_page.get_dynamic_table_row_count_home()
    column_count = home_page.get_dynamic_table_column_count_home()
    logger.info(f"Headers count: {len(headers)}, Data rows: {len(data)}, Row count: {row_count}, Column count: {column_count}")
    assert len(data) == row_count
    assert column_count == len(headers)
    for i, row in enumerate(data):
        assert len(row) == column_count, f"Row {i} has {len(row)} columns, expected {column_count}"
    for row_idx in range(min(3, row_count)):
        for col_idx in range(min(3, column_count)):
            cell_value = home_page.get_dynamic_cell_value_home(row_idx, col_idx)
            assert cell_value is not None
            assert cell_value == data[row_idx][col_idx]


# ===== Slider Tests =====
@pytest.mark.slider
def test_set_price_slider(home_page):
    logger.info("Running test_set_price_slider")
    min_price, max_price = home_page.set_price_slider(100, 250)
    logger.info(f"Slider set to: {min_price} - {max_price}")
    assert 95 <= min_price <= 105
    assert 245 <= max_price <= 255


@pytest.mark.slider
def test_reset_price_slider(home_page):
    logger.info("Running test_reset_price_slider")
    set_min, set_max = home_page.set_price_slider(120, 220)
    logger.info(f"Slider set to: {set_min} - {set_max}")
    min_price, max_price = home_page.reset_price_slider()
    logger.info(f"Slider reset to: {min_price} - {max_price}")
    assert min_price == 75
    assert max_price == 300

# ===== Pagination Web Table Tests =====
@pytest.mark.pagination_table
def test_pagination_table_headers(home_page):
    logger.info("Running test_pagination_table_headers")

    expected_headers = ["ID", "Name", "Price", "Select"]

    headers = home_page.get_pagination_table_headers()

    logger.info(f"Pagination headers: {headers}")

    assert isinstance(headers, list)
    assert headers == expected_headers
    assert len(headers) == 4


@pytest.mark.pagination_table
def test_pagination_total_pages(home_page):
    logger.info("Running test_pagination_total_pages")

    total_pages = home_page.get_total_pages()

    logger.info(f"Total pagination pages: {total_pages}")

    assert isinstance(total_pages, int)
    assert total_pages == 4


@pytest.mark.pagination_table
def test_pagination_table_data(home_page):
    logger.info("Running test_pagination_table_data")

    data = home_page.get_pagination_table_data()

    logger.info(f"Pagination data: {data}")

    assert isinstance(data, list)
    assert len(data) > 0

    for record in data:
        assert "ID" in record
        assert "Name" in record
        assert "Price" in record
        assert "Checkbox_Selected" in record


@pytest.mark.pagination_table
def test_select_product_from_pagination(home_page):
    logger.info("Running test_select_product_from_pagination")

    product_name = "Laptop"

    result = home_page.select_product_by_name(product_name)

    logger.info(f"Product selection result: {result}")

    assert result is True


@pytest.mark.pagination_table
@pytest.mark.parametrize(
    "product_name",
    ["Smartphone", "Tablet", "Wireless Earbuds"]
)
def test_select_multiple_products(home_page, product_name):

    logger.info(f"Running test_select_multiple_products for {product_name}")

    result = home_page.select_product_by_name(product_name)

    assert result is True


@pytest.mark.pagination_table
def test_pagination_table_summary(home_page):
    logger.info("Running test_pagination_table_summary")

    summary = home_page.get_pagination_table_summary()

    logger.info(f"Pagination summary: {summary}")

    assert isinstance(summary, dict)

    assert "total_pages" in summary
    assert "total_rows" in summary
    assert "headers" in summary
    assert "records" in summary

    assert summary["total_pages"] == 4
    assert summary["total_rows"] > 0
    assert len(summary["headers"]) == 4
    assert len(summary["records"]) == summary["total_rows"]


@pytest.mark.pagination_table
def test_pagination_table_data_consistency(home_page):

    logger.info("Running test_pagination_table_data_consistency")

    headers = home_page.get_pagination_table_headers()
    data = home_page.get_pagination_table_data()
    pages = home_page.get_total_pages()

    logger.info(f"Headers: {headers}")
    logger.info(f"Pages: {pages}")
    logger.info(f"Records: {len(data)}")

    assert len(headers) == 4
    assert pages == 4
    assert len(data) >= 20

    for record in data:
        assert isinstance(record["ID"], str)
        assert isinstance(record["Name"], str)
        assert "$" in record["Price"]


@pytest.mark.broken_links
def test_broken_links_ui_and_status_validation(home_page):

    logger.info("Running test_broken_links_ui_and_status_validation")

    results = home_page.click_broken_links_and_capture_titles()

    # ===== Basic structure validation =====
    assert isinstance(results, list)
    assert len(results) > 0, "No broken links found on page"

    for i, result in enumerate(results):

        logger.info(f"Validating result {i}: {result['url']}")

        # ===== URL must exist =====
        assert result["url"] is not None
        assert result["url"] != ""

        # ===== Status code validation =====
        assert "status_code" in result, "Status code missing in result"

        status = result["status_code"]

        assert status is not None, f"Status code not fetched for {result['url']}"

        logger.info(f"Status code for {result['url']}: {status}")

        # ===== Broken link rules =====
        assert status >= 400, f"Expected broken link, but got {status} for {result['url']}"

        # ===== UI validation =====
        if result.get("title"):
            assert isinstance(result["title"], str)

        if result.get("final_url"):
            assert isinstance(result["final_url"], str)

    logger.info("Broken links validation test completed successfully")


# ===== SVG Icons Test =====
@pytest.mark.svg
def test_handle_svg_icons(home_page):
    logger.info("Running test_handle_svg_icons")

    red, green, blue = home_page.handle_svg_icons()

    logger.info(f"SVG Values -> Red: {red}, Green: {green}, Blue: {blue}")

    assert red is not None or green is not None or blue is not None, \
        "No SVG icons were interacted with"

    for color, value in [("Red", red), ("Green", green), ("Blue", blue)]:
        if value is not None:
            logger.info(f"{color} SVG fill value: {value}")
            assert isinstance(value, str), f"{color} SVG value should be string"
            assert value != "", f"{color} SVG value should not be empty"

    logger.info("SVG icons test passed successfully")


# ===== Shadow DOM Tests =====
@pytest.mark.shadow_dom
def test_shadow_info_text(home_page):
    logger.info("Running test_shadow_info_text")

    text = home_page.get_shadow_info_text()

    logger.info(f"Shadow info text: {text}")

    assert text is not None
    assert text != ""
    assert isinstance(text, str)


@pytest.mark.shadow_dom
def test_nested_shadow_text(home_page):
    logger.info("Running test_nested_shadow_text")

    text = home_page.get_nested_shadow_text()

    logger.info(f"Nested shadow text: {text}")

    assert text is not None
    assert text != ""
    assert isinstance(text, str)


@pytest.mark.shadow_dom
def test_shadow_link_navigation(home_page):
    logger.info("Running test_shadow_link_navigation")

    title = home_page.click_shadow_link()

    logger.info(f"Shadow link opened title: {title}")

    assert title is not None
    assert isinstance(title, str)
    assert title.strip() != ""


@pytest.mark.shadow_dom
@pytest.mark.parametrize("input_text", [
    "Hello Shadow",
    "Test123",
    "Automation Rocks"
])
def test_shadow_textbox_input(home_page, input_text):
    logger.info(f"Running test_shadow_textbox_input with: {input_text}")

    value = home_page.enter_shadow_text(input_text)

    logger.info(f"Entered value: {value}")

    assert value == input_text


@pytest.mark.shadow_dom
def test_shadow_checkbox(home_page):
    logger.info("Running test_shadow_checkbox")

    state = home_page.click_shadow_checkbox()

    logger.info(f"Checkbox state after click: {state}")

    assert state is True


@pytest.mark.shadow_dom
def test_shadow_file_upload(home_page):
    logger.info("Running test_shadow_file_upload")

    file_path = "/Users/jatin.bhardwaj/Documents/New/Automation-Testing-Practice-Framework/File 1 .pdf"

    result = home_page.upload_shadow_file(file_path)

    logger.info(f"Shadow file upload result: {result}")

    assert result is True

