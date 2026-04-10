# Automation Testing Practice Framework 🚀

A **Selenium-based Automation Testing Framework** built using **Python, Pytest, and Page Object Model (POM)** architecture.
This framework is designed to demonstrate **clean architecture, reusable components, scalable design, and industry-level automation practices**.

---

# 📌 Framework Overview

This framework automates UI testing for a practice web application and is structured to ensure:

* Clean Page Object Model (POM)
* Reusable UI helper methods
* Scalable test structure
* Separation of concerns
* Easy maintenance
* CI/CD readiness
* Cross-browser compatibility
* Robust logging and reporting

---

# 🏗 Framework Architecture

```
Automation-Testing-Practice-Framework/

│
├── BasePage/
│      Base_Page.py
│
├── Helpers/
│      Helpers_Page.py
│
├── Pages/
│      Home_Page.py
│
├── Locators/
│      Home_Page_Locators.py
│
├── Tests/
│      test_cases.py
│
├── Utils/
│      logger.py
│
├── TestData/
│      file1.pdf
│      file2.pdf
│
├── Config/
│      config.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# 🧠 Design Pattern Used

## Page Object Model (POM)

### Structure

```
BasePage → Core Selenium actions
HelpersPage → Reusable UI utilities
HomePage → Page-specific logic
Tests → Test validation
```

### Flow

```
Tests → HomePage → HelpersPage → BasePage → Selenium WebDriver
```

---

# ⚙️ Tech Stack

| Tool              | Purpose              |
| ----------------- | -------------------- |
| Python            | Programming Language |
| Selenium          | Web Automation       |
| Pytest            | Test Framework       |
| Page Object Model | Design Pattern       |
| WebDriverWait     | Synchronization      |
| Logging           | Debugging            |
| Pytest Markers    | Test grouping        |
| ActionChains      | Advanced UI actions  |

---

# ✨ Features

### ✔ Page Object Model Implementation

* Clean separation of UI logic
* Reusable components
* Easy to maintain

---

### ✔ Reusable BasePage

Contains:

* driver handling
* wait methods
* click
* send keys
* element visibility
* scrolling
* alerts
* window switching

---

### ✔ HelpersPage

Reusable UI utilities:

* hover
* dropdown selection
* drag and drop
* slider movement
* table handling
* alert handling
* window handling
* date picker
* copy text

---

### ✔ HomePage

Page-specific methods:

* form filling
* search functionality
* dynamic buttons
* alerts
* dropdowns
* tables
* file upload
* slider
* date picker
* drag and drop

---

### ✔ Pytest Test Suite

Includes:

* smoke tests
* form tests
* search tests
* alert tests
* navigation tests
* dropdown tests
* table tests
* slider tests
* file upload tests
* date picker tests

---

# 🛠 Installation

## Step 1: Clone Repository

```
git clone https://github.com/your-username/automation-testing-practice-framework.git
```

```
cd automation-testing-practice-framework
```

---

## Step 2: Create Virtual Environment

```
python -m venv venv
```

### Activate

#### Mac/Linux

```
source venv/bin/activate
```

#### Windows

```
venv\Scripts\activate
```

---

## Step 3: Install Dependencies

```
pip install -r requirements.txt
```

---

# ▶️ Running Tests

## Run All Tests

```
pytest
```

---

## Run With Logs

```
pytest -v
```

---

## Run Smoke Tests

```
pytest -m smoke
```

---

## Run Form Tests

```
pytest -m form
```

---

## Run Dynamic Table Tests

```
pytest -m dynamic_table
```

---

# 🧪 Pytest Markers

Defined in `pytest.ini`

```
smoke
form
search
alerts
navigation
dropdown
dynamic_table
slider
upload
datepicker
```

---

# 📂 Test Data

Files stored in:

```
TestData/
```

Example:

```
file1.pdf
file2.pdf
```

Used for file upload testing.

---

# 📊 Logging

Custom logger is implemented.

```
Utils/logger.py
```

Logs:

* test execution
* actions
* failures
* debugging information

---

# 🔄 Reusability

Framework supports adding new pages easily.

### Add New Page

```
Create locators
Create page class
Extend HelpersPage
Write tests
```

Example:

```
LoginPage
DashboardPage
SearchPage
```

No BasePage modification required.

---

# 🧩 Example Test

```python
def test_enter_name(home_page):
    home_page.enter_name("Jatin")
    assert home_page.get_name() == "Jatin"
```

Clean and readable.

---

# 🧪 Example Page Method

```python
def enter_name(self, name):
    self.enter_text(HomePageLocators.NAME_LOCATOR, name)
```

Simple and reusable.

---

# 🚀 CI/CD Ready

Framework can be integrated with:

* GitHub Actions
* Jenkins
* GitLab CI
* Azure DevOps

Command:

```
pytest -v --html=report.html
```

---

# 📈 Future Enhancements

* Allure Reporting
* Parallel execution
* Docker support
* BrowserStack integration
* API testing
* Database validation
* Performance testing

---

# 👨‍💻 Author

**Jatin Bhardwaj**

Automation Testing Practice Framework

---

# ⭐ Conclusion

This framework demonstrates:

* Clean architecture
* Proper POM implementation
* Reusable automation design
* Scalable test structure
* Industry-level automation practices

Suitable for:

* learning automation
* portfolio project
* interview showcase
* real-world test automation foundation

---

**Happy Testing 🚀**
