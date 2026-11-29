
# Restful Booker API Automation Testing

[![API pytest](https://github.com/halovie123/api-automation-pytest/actions/workflows/pytest.yml/badge.svg)](https://github.com/halovie123/api-automation-pytest/actions/workflows/pytest.yml)

## Project Overview

This project demonstrates automated REST API testing using Python, pytest, and Requests.

The automation framework contains **30 API test cases** for the Restful Booker API.

The test suite covers:

- API Health Check
- Authentication Testing
- CRUD Operations
- Positive and Negative Testing
- Data-Driven Testing
- JSON Schema Validation
- API Response Validation
- Automated Test Data Setup and Cleanup

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| pytest | Test automation framework |
| Requests | HTTP API requests |
| JSON Schema | Response schema validation |
| pytest-html | HTML test reports |
| Allure Report | Detailed test reporting |
| GitHub Actions | Continuous Integration |
| Git & GitHub | Version control |

## Test Execution Results

The following results were verified on GitHub Actions on November 27, 2026.

| Metric | Result |
|---|---|
| Total Test Cases | 30 |
| Passed | 30 |
| Failed | 0 |
| Pass Rate | 100% |
| Test Duration | 1.12 seconds |
| CI Status | Success |

[View Successful GitHub Actions Run](https://github.com/halovie123/api-automation-pytest/actions/runs/46029756239)

> These results represent a verified CI execution. The Restful Booker API is a public demo service, so future execution results may vary.


## Project Structure

```text
api-automation-pytest/
|
|-- .github/
|   |-- workflows/
|       |-- pytest.yml
|
|-- api/
|   |-- __init__.py
|   |-- booking_client.py
|
|-- config/
|   |-- __init__.py
|   |-- settings.py
|
|-- data/
|   |-- bookings.json
|
|-- tests/
|   |-- test_booking.py
|   |-- test_booking_extended.py
|
|-- conftest.py
|-- settings.py
|-- pytest.ini
|-- requirements.txt
|-- .gitignore
|-- README.md
```

### Folder and File Descriptions

| Component | Description |
|---|---|
| `api/booking_client.py` | Encapsulates HTTP requests for booking operations |
| `config/settings.py` | Manages API URL, timeout and credentials |
| `data/bookings.json` | Stores reusable test data |
| `tests/test_booking.py` | Contains the first 16 API test cases |
| `tests/test_booking_extended.py` | Contains 14 additional API test cases |
| `conftest.py` | Defines pytest fixtures, setup and teardown |
| `pytest.ini` | Configures pytest and custom markers |
| `requirements.txt` | Lists required Python packages |
| `.github/workflows/pytest.yml` | Automates test execution with GitHub Actions |

### Framework Design

The framework separates responsibilities into three layers:

- **API Client Layer:** Handles HTTP requests and authentication.
- **Test Layer:** Defines test scenarios and assertions.
- **Fixture & Data Layer:** Manages reusable test data, setup and cleanup.

This structure improves code reusability, readability and maintainability.


## API endpoints covered

| Method | Endpoint | Coverage |
| --- | --- | --- |
| `GET` | `/ping` | API health check |
| `POST` | `/auth` | Successful and invalid authentication |
| `GET` | `/booking` | List bookings and filter by first/last name |
| `POST` | `/booking` | Create a booking |
| `GET` | `/booking/{id}` | Retrieve booking; verify unknown/deleted IDs |
| `PUT` | `/booking/{id}` | Authenticated update and unauthorized update |
| `PATCH` | `/booking/{id}` | Authenticated partial update |
| `DELETE` | `/booking/{id}` | Delete and verify deletion |


## API Test Cases

The project includes **30 automated API test cases** covering
authentication, booking management, CRUD operations, response
validation, and negative testing.

| Test ID | Test Scenario | Test Type |
|---|---|---|
| TC01 | Verify API health check | Smoke |
| TC02 | Verify authentication with valid credentials | Smoke |
| TC03 | Verify authentication with incorrect password | Negative |
| TC04 | Verify authentication with empty username | Negative |
| TC05 | Verify authentication with empty password | Negative |
| TC06 | Verify booking list retrieval | Positive |
| TC07 | Verify booking creation with valid data | Positive |
| TC08 | Verify retrieval of a newly created booking | Smoke |
| TC09 | Validate booking response against JSON Schema | Schema |
| TC10 | Verify GET returns 404 for unknown booking | Negative |
| TC11 | Filter bookings by firstname | Positive |
| TC12 | Filter bookings by lastname | Positive |
| TC13 | Verify authorized PUT updates booking data | Positive |
| TC14 | Verify PUT without authentication is rejected | Negative |
| TC15 | Verify authorized PATCH updates additionalneeds | Positive |
| TC16 | Verify authorized DELETE removes booking | Smoke |
| TC17 | Verify newly created booking appears in list | Positive |
| TC18 | Validate booking IDs in response list | Validation |
| TC19 | Filter bookings by firstname and lastname | Positive |
| TC20 | Verify booking response Content-Type | Validation |
| TC21 | Verify booking check-in and check-out dates | Positive |
| TC22 | Verify depositpaid and additionalneeds fields | Positive |
| TC23 | Create booking with totalprice = 0 | Data-Driven |
| TC24 | Create booking with totalprice = 1 | Data-Driven |
| TC25 | Create booking with totalprice = 9999 | Data-Driven |
| TC26 | Verify authorized PUT updates lastname | Positive |
| TC27 | Verify authorized PUT updates depositpaid | Positive |
| TC28 | Verify authorized PUT updates bookingdates | Positive |
| TC29 | Verify authorized PATCH updates lastname | Positive |
| TC30 | Verify PATCH without authentication is rejected | Negative |

### Test Design Techniques

The automated test suite applies:

- Positive Testing
- Negative Testing
- Data-Driven Testing using pytest.mark.parametrize
- JSON Schema Validation
- CRUD Testing
- Response Status and Body Validation
- Test Data Setup and Teardown using pytest fixtures

### Test Organization

- `test_booking.py`: 16 test cases (TC01–TC16)
- `test_booking_extended.py`: 14 test cases (TC17–TC30)

Parameterized tests are counted as separate executed test cases.

The framework uses reusable API clients, fixtures, and helper
functions to reduce code duplication and improve maintainability.


## Fixtures and test isolation

Fixtures in `conftest.py`:

- **`api`** (`scope="session"`): creates a reusable `requests.Session` with JSON headers, then closes it after the test session.
- **`token`** (`scope="session"`): authenticates with `/auth` and checks that a non-empty token was returned.
- **`booking`** (function scope): creates a new booking and yields `(booking_id, payload)` to an individual test. After the test, it checks whether the booking still exists and attempts to delete it with Basic Auth.

Tests using `booking` do not depend on a hard-coded ID or the execution order of another test. Cleanup is **best effort** because external demo API failures or resets can occur.


## Installation & Setup

### Prerequisites

- Python 3.12
- Git
- Internet connection
- VS Code (recommended)
- Allure CLI (optional, for viewing Allure reports)

### 1. Clone the Repository

```bash
git clone https://github.com/halovie123/api-automation-pytest.git

cd api-automation-pytest
```

### 2. Create a Virtual Environment

Windows (CMD):

```bat
python -m venv .venv

.venv\Scripts\activate.bat
```

Windows (PowerShell):

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Environment Configuration

The framework reads API settings from
`config/settings.py`.

| Variable | Description |
|---|---|
| BASE_URL | Restful Booker API URL |
| API_TIMEOUT | HTTP request timeout |
| RB_USERNAME | API authentication username |
| RB_PASSWORD | API authentication password |

Default API URL:

https://restful-booker.herokuapp.com

The project uses public demo credentials for local testing.

GitHub Actions uses repository secrets for credentials.

## Running Automated Tests

### Run All API Tests

```bash
python -m pytest -v
```

Expected test count: 30.

### Run Smoke Tests

```bash
python -m pytest -m smoke -v
```

### Run Basic Test Suite

```bash
python -m pytest tests/test_booking.py -v
```

### Run Extended Test Suite

```bash
python -m pytest tests/test_booking_extended.py -v
```

### Run a Specific Test

```bash
python -m pytest -k "auth" -v
```

## Test Reporting

The framework supports three reporting formats:

- pytest-html
- JUnit XML
- Allure Report

### 1. Generate HTML Report

```bash
python -m pytest -v --html=reports/report.html --self-contained-html
```

Output:

`reports/report.html`

On Windows CMD, open the report with:

```bat
start "" "reports\report.html"
```

### 2. Generate JUnit XML Report

```bash
python -m pytest -v --junitxml=reports/report.xml
```

Output:

`reports/report.xml`

### 3. Generate Allure Report

```bash
python -m pytest -v --alluredir=allure-results --clean-alluredir
```

View the results using Allure CLI:

```bash
allure serve allure-results
```

### 4. Generate All Reports in One Run

```bash
python -m pytest -v --html=reports/report.html --self-contained-html --junitxml=reports/report.xml --alluredir=allure-results --clean-alluredir
```

The report directories are excluded from version control
using `.gitignore`.

## Test Execution Results

The automated test suite includes 30 API test cases.

A verified GitHub Actions run on November 27, 2026
completed successfully:

- Total: 30 tests
- Passed: 30
- Failed: 0
- Execution time: 1.12 seconds

[View Verified CI Run](https://github.com/halovie123/api-automation-pytest/actions/runs/46029756239)

Results may vary because Restful Booker is a shared
public demo API.


## Test Report Screenshots

### Pytest HTML Report

The screenshot below shows the automated API test
execution results generated using pytest-html.

![Pytest HTML Report](docs/images/pytest-html-report.png)


### Allure Report

The screenshot below shows the automated API
test execution results generated using Allure Report.

![Allure Report](docs/images/allure-report.png)



## CI/CD with GitHub Actions

This project uses GitHub Actions to automatically execute
the API test suite whenever code is pushed to GitHub.

### Workflow Configuration

Workflow file:

`.github/workflows/pytest.yml`

Workflow name: **API pytest**

### CI/CD Pipeline

The automated workflow performs the following steps:

1. Checkout the repository source code.
2. Set up Python 3.12.
3. Install project dependencies.
4. Execute all 30 API tests using pytest.
5. Generate pytest-html and JUnit XML reports.
6. Generate the Allure Report.
7. Upload test reports as GitHub Actions artifacts.

### Workflow Triggers

The workflow runs automatically on:

- Push events.
- Manual execution using workflow_dispatch.

### Test Reports

After each CI execution, the available reports are
uploaded as an artifact named `pytest-report`.

The artifact contains:

- `reports/report.html`
- `reports/report.xml`
- `allure-results/`
- `allure-report/`

### CI/CD Execution Results

A verified GitHub Actions run completed successfully
on November 27, 2026.

| Metric | Result |
|---|---|
| Total Tests | 30 |
| Passed | 30 |
| Failed | 0 |
| Execution Time | 1.12 seconds |
| Workflow Status | Success |

### GitHub Actions Links

[View GitHub Actions Workflow](https://github.com/halovie123/api-automation-pytest/actions/workflows/pytest.yml)

[View Successful CI Run - 30 Passed](https://github.com/halovie123/api-automation-pytest/actions/runs/46029756239)

> The results above are from a verified CI run.
> Future results may vary because the API is a public
> demo service.



## Observations and limitations

- The public demo API returns HTTP `200` with `{"reason": "Bad credentials"}` for the invalid-login scenarios tested. Tests assert this observed behavior; it should not be treated as a general recommendation for API authentication design.
- Health-check and successful deletion are asserted as `201` according to the current demo behavior exercised by the suite.
- The scope is functional API testing, **not** performance, security penetration testing, load testing, or exhaustive schema validation.
- The public demo database may reset. Fixtures create fresh booking data and attempt cleanup to minimize cross-test dependencies.
- No product defect has been confirmed from this successful run alone. A genuine bug report needs clear steps to reproduce, an agreed expected result, an actual result, and evidence.

## Related project and documentation

- [Project 2 Part 1 — Restful Booker Postman & Newman](https://github.com/halovie123/api-testing-restful-booker)
- [Restful Booker](https://restful-booker.herokuapp.com/)
- [pytest](https://docs.pytest.org/)
- [Requests Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [jsonschema](https://python-jsonschema.readthedocs.io/)
- [Allure Report for pytest](https://allurereport.org/docs/pytest/)
- [GitHub Actions](https://docs.github.com/en/actions)

---

**Portfolio focus:** automated REST API testing, test-data fixtures, parametrization, JSON Schema validation, reporting, and continuous integration.
