# QA Automation Project

UI and API test automation project using Python, Pytest, and Playwright.

## Tech Stack

- Python
- Pytest
- Playwright
- Requests

## UI Testing (SauceDemo)

- Login success and failure
- Add and remove cart items
- Checkout success and required field validation
- Product sorting by price

## API Testing (JSONPlaceholder)

- GET, POST, PUT, DELETE requests
- HTTP status code validation
- Response body validation
- Query parameter validation

## Setup

### 1. Create a virtual environment

```bash
python3 -m venv venv
```

### 2. Activate the virtual environment

macOS / Linux

```bash
source venv/bin/activate
```

Windows

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Install Chromium

```bash
python -m playwright install chromium
```

## Run Tests

Run all tests

```bash
python -m pytest -v
```

Run UI checkout tests

```bash
python -m pytest -v test_checkout.py
```

Run API tests

```bash
python -m pytest -v test_api.py
```

Run UI tests with the browser visible

```bash
python -m pytest -v test_login.py --headed
```

## Test Design

- Page Object Model (POM) for UI interactions
- Pytest fixtures for shared test setup
- Pytest parametrization for multiple test cases
- Playwright assertions for UI validation

## Test Applications

- UI: https://www.saucedemo.com/
- API: https://jsonplaceholder.typicode.com/