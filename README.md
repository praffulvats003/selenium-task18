# Task 18 — Zenclass BDD Automation (Behave + Allure + POM)

> Automate **Login and Logout** on [zenclass.in](https://www.zenclass.in/login) using **Python BDD Behave Framework** with **Page Object Model (POM)**, **Allure Report** in both **HTML and JSON format**.

---

## 🗂️ Project Structure

```
task-18-zenclass-bdd/
├── behave.ini                        # Behave config — Allure formatter
├── requirements.txt
├── README.md
│
├── pages/
│   ├── base_page.py                  # Base class with shared WebDriverWait helpers
│   ├── login_page.py                 # Login page locators + actions
│   └── dashboard_page.py             # Dashboard + logout locators + actions
│
└── features/
    ├── zenclass_login.feature        # BDD Gherkin scenarios
    ├── environment.py                # Browser setup/teardown hooks
    └── steps/
        └── login_steps.py            # Step definitions mapped to POM actions
```

---

## ⚙️ Prerequisites

- Python 3.8+
- Google Chrome + ChromeDriver
- Allure CLI → [Install here](https://docs.qameta.io/allure/#_installing_a_commandline)
  ```bash
  # Windows (via Scoop)
  scoop install allure
  ```

---

## 🚀 Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Add your credentials in features/steps/login_steps.py
VALID_USERNAME = "your_email@gmail.com"
VALID_PASSWORD = "your_password"

# 3. Run all BDD scenarios and generate Allure results
behave -f allure_behave.formatter:AllureFormatter -o allure-results

# 4. Generate and open Allure HTML report
allure serve allure-results

# 5. Generate Allure JSON + HTML report as files
allure generate allure-results --clean -o allure-report
```

---

## 🧪 BDD Scenarios

| # | Scenario | Type |
|---|----------|------|
| 1 | Validate username input box is visible | ✅ Positive |
| 2 | Validate password input box is visible | ✅ Positive |
| 3 | Validate login button is visible | ✅ Positive |
| 4 | Successful login with valid credentials | ✅ Positive |
| 5 | Validate logout functionality | ✅ Positive |
| 6 | Unsuccessful login with invalid credentials | ❌ Negative |
| 7 | Unsuccessful login with wrong password only | ❌ Negative |
| 8 | Login with empty username and password | ❌ Negative |
| 9 | Login with empty password only | ❌ Negative |

---

## 🔑 Key Concepts Used

- **BDD Behave** — Gherkin `.feature` files with `Given/When/Then` scenarios
- **POM** — `LoginPage` and `DashboardPage` inherit from `BasePage`
- **Python OOP** — Class-based encapsulation of locators and actions
- **Allure Report** — HTML + JSON reports via `allure-behave` formatter
- **environment.py** — `before_scenario` / `after_scenario` hooks for browser lifecycle
- **Explicit Waits** — `WebDriverWait` with `expected_conditions`; no `time.sleep()`

---

## 📦 Dependencies

```
selenium
behave
allure-behave
```

---

## 👤 Author

**Prafful** | BCA Student | QA Automation Learner
Guvi Coursework — Task 18
