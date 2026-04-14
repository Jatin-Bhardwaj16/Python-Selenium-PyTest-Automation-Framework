from selenium.webdriver.common.by import By

class HomePageLocators:

    SUB_TITLE_LOCATOR = (By.XPATH, "//span[normalize-space()='For Selenium, Cypress & Playwright']")

    NAME_LOCATOR = (By.XPATH, "//input[@id='name']")

    EMAIL_LOCATOR = (By.XPATH, "//input[@id='email']")

    PHONE_LOCATOR = (By.XPATH, "//input[@id='phone']")

    ADDRESS_LOCATOR = (By.XPATH, "//textarea[@id='textarea']")

    MOBILE_LABELS_LOCATOR = (By.XPATH, "//div[@id='mobiles']//label")

    HEADER_LINKTEXT_LOCATOR = (By.XPATH, "//div[@class='widget PageList' and @id='PageList2']//ul//li//a")

    SEARCH_BAR_LOCATOR = (By.XPATH, "//input[@id='Wikipedia1_wikipedia-search-input']")

    SEARCH_RESULTS_LOCATOR = (By.XPATH,"//div[@id='wikipedia-search-result-link']//a")

    MORE_LINKTEXT_LOCATOR = (By.XPATH, "//div[@id='Wikipedia1_wikipedia-search-more']//a")

    DYNAMIC_BUTTON_LOCATOR = (By.XPATH, "//button[contains(@onclick,'toggleButton')]")

    DYNAMIC_START_BUTTON_LOCATOR = (By.XPATH, "//button[normalize-space()='START']")

    DYNAMIC_STOP_BUTTON_LOCATOR = (By.XPATH, "//button[normalize-space()='STOP']")

    SIMPLE_ALERT_BUTTON_LOCATOR = (By.XPATH,"//button[@id='alertBtn']")

    CONFIRMATION_ALERT_BUTTON_LOCATOR  = (By.ID,"confirmBtn")

    PROMPT_ALERT_BUTTON_LOCATOR  = (By.ID,"promptBtn")

    NEW_TAB_BUTTON_LOCATOR = (By.XPATH,"//button[@onclick='myFunction()']")

    POPUP_WINDOWS_BUTTON_LOCATOR = (By.ID,"PopUp")

    RADIO_BUTTONS_LOCATOR = (By.XPATH,"//input[@name='gender' and @type='radio']")

    CHECKBOXES_LOCATOR = (By.XPATH,"//input[@class='form-check-input' and @type='checkbox']")

    COUNTRY_LOCATOR = (By.ID,"country")

    COLORS_LOCATOR = (By.ID, "colors")

    SORTED_LIST_LOCATOR = (By.ID, "animals")

    SCROLLING_DROPDOWN_LOCATOR = (By.XPATH, "//input[@id='comboBox']")

    SCROLLING_DROPDOWN_OPTIONS = (By.XPATH, "//input[@id='comboBox']/following-sibling::div//div")

    POINT_ME_LOCATOR = (By.XPATH, "//button[text()='Point Me']")

    MOBILES_LOCATOR = (By.XPATH, "//a[text()='Mobiles']")

    LAPTOPS_LOCATOR = (By.XPATH, "//a[text()='Laptops']")

    FIELD1_LOCATOR = (By.ID, "field1")

    FIELD2_LOCATOR = (By.ID, "field2")

    COPY_TEXT_LOCATOR = (By.XPATH, "//button[normalize-space()='Copy Text']")

    SOURCE_LOCATOR = (By.XPATH, "//p[normalize-space()='Drag me to my target']")

    TARGET_LOCATOR = (By.XPATH, "//div[@id='droppable']")

    DATE_PICKER1_LOCATOR = (By.XPATH,"//input[@id='datepicker']")

    DATE_PICKER_2_LOCATOR = (By.ID, "txtDate")

    DATE_PICKER_2_YEAR_LOCATOR = (By.CLASS_NAME, "ui-datepicker-year")

    DATE_PICKER_2_MONTH_LOCATOR = (By.CLASS_NAME, "ui-datepicker-month")

    DATE_PICKER_2_NEXT_LOCATOR = (By.XPATH, "//a[@title='Next']")

    DATE_PICKER_2_PREV_LOCATOR = (By.XPATH, "//a[@title='Prev']")

    DATE_PICKER_2_ALL_DATES_LOCATOR = (By.XPATH, "//table[@class='ui-datepicker-calendar']//a")

    START_DATE_LOCATOR = (By.XPATH, "//input[@id='start-date']")

    END_DATE_LOCATOR = (By.XPATH, "//input[@id='end-date']")

    SUBMIT_BUTTON_LOCATOR = (By.XPATH, "//button[@class='submit-btn']")

    RESULT_LOCATOR = (By.XPATH, "//div[@id='result']")

    SINGLE_FILE_INPUT_LOCATOR = (By.XPATH, "(//input[@type='file'])[1]")

    SINGLE_FILE_UPLOAD_LOCATOR = (By.XPATH, "//button[normalize-space()='Upload Single File']")

    SINGLE_FILE_STATUS_LOCATOR = (By.XPATH, "//p[@id='singleFileStatus']")

    MULTIPLE_FILES_INPUT_LOCATOR = (By.XPATH, "(//input[@type='file'])[2]")

    MULTIPLE_FILES_UPLOAD_LOCATOR = (By.XPATH, "//button[normalize-space()='Upload Multiple Files']")

    MULTIPLE_FILES_STATUS_LOCATOR = (By.XPATH, "//p[@id='multipleFilesStatus']")

    STATIC_WEB_TABLE_LOCATOR = (By.XPATH, "//table[@name='BookTable']")

    STATIC_WEB_TABLE_ROWS_LOCATOR = (By.XPATH, "//table[@name='BookTable']//tr")

    STATIC_WEB_TABLE_COLOUMNS_LOCATOR = (By.XPATH, "//table[@name='BookTable']//tr[1]//th")

    DYNAMIC_WEB_TABLE_LOCATOR = (By.XPATH, "//table[@id='taskTable']")

    DYNAMIC_WEB_TABLE_ROWS_LOCATOR = (By.XPATH, "//table[@id='taskTable']//tr")

    DYNAMIC_WEB_TABLE_COLOUMNS_LOCATOR = (By.XPATH, "//table[@id='taskTable']//tr[1]//th")

    DISPLAY_VALUES_LOCATOR = (By.XPATH, "//div[@id='displayValues']//p")

    PAGINATION_TABLE_LOCATOR = (By.XPATH, "//table[@id='productTable']")

    PAGINATION_ROWS_LOCATOR = (By.XPATH, "//table[@id='productTable']//tbody/tr")

    PAGINATION_COLUMNS_LOCATOR = (By.XPATH, "//table[@id='productTable']//th")

    PAGINATION_ROW_VALUES_LOCATOR = (By.XPATH, "//table[@id='productTable']//tbody/tr/td")

    PAGINATION_CHECKBOXES_LOCATOR = (By.XPATH, "//table[@id='productTable']//tbody/tr/td[4]//input")

    PAGINATION_PAGES_LOCATOR = (By.XPATH, "//ul[@id='pagination']//li/a")

    SLIDER_RANGE_LOCATOR = (By.XPATH, "//div[@id='slider-range']")

    SLIDER_INITIAL_HANDLE_LOCATOR = (By.XPATH, "(//div[@id='slider-range']//span[contains(@class,'ui-slider-handle')])[1]")

    SLIDER_FINAL_HANDLE_LOCATOR = (By.XPATH, "(//div[@id='slider-range']//span[contains(@class,'ui-slider-handle')])[2]")

    SLIDER_PRICE_TEXT_LOCATOR = (By.XPATH, "//input[@id='amount']")

    LAPTOP_LINKS_LOCATOR = (By.XPATH, "//div[@id='laptops']//a")

    BROKEN_LINKS_LOCATOR = (By.XPATH, "//div[@id='broken-links']//a")

    RED_SVG_LOCATOR = (By.XPATH, "//*[name()='circle' and contains(@cx,'15')]")

    GREEN_SVG_LOCATOR = (By.XPATH, "//*[name()='rect' and contains(@x,'3')]")

    BLUE_SVG_LOCATOR = (By.XPATH, "//*[name()='polygon' and contains(@points,'15,3 3,27 ')]")

    SHADOW_INFO = [(By.CSS_SELECTOR, "#shadow_host"), (By.CSS_SELECTOR, ".info")]

    SHADOW_NESTED_TEXT = [(By.CSS_SELECTOR, "#shadow_host"), (By.CSS_SELECTOR, "#nested_shadow_host"),
    (By.CSS_SELECTOR, "div:nth-child(1) > div:nth-child(1)")]
    
    SHADOW_LINK = [(By.CSS_SELECTOR, "#shadow_host"), (By.CSS_SELECTOR, "a[href='https://www.pavantestingtools.com/']")]

    SHADOW_TEXTBOX = [(By.CSS_SELECTOR, "#shadow_host"), (By.CSS_SELECTOR, "input[type='text']")]

    SHADOW_CHECKBOX = [(By.CSS_SELECTOR, "#shadow_host"), (By.CSS_SELECTOR, "input[type='checkbox']")]

    SHADOW_FILE_UPLOAD = [(By.CSS_SELECTOR, "#shadow_host"), (By.CSS_SELECTOR, "input[type='file']")]

   
