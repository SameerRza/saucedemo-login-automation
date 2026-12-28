# Sauce Demo Login Tests

A beginner-friendly Python, Playwright, and Pytest project with three login tests for [Sauce Demo](https://www.saucedemo.com/): a successful login, a locked-out user, and an incorrect password.

## Setup

Creating a virtual environment is optional. In PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the Python packages and Chromium browser:

```powershell
pip install -r requirements.txt
playwright install chromium
```

## Run the tests

Run headless (the default):

```powershell
pytest
```

Run with the browser visible:

```powershell
pytest --headed
```

Expected result: **3 passed**.