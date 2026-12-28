# Playwright POM Framework

[![tests](https://github.com/aditya4731/playwright-pom-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/aditya4731/playwright-pom-framework/actions) ![License: MIT](https://img.shields.io/badge/license-MIT-blue)

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Playwright](https://img.shields.io/badge/playwright-pytest-green)

A small UI test automation framework using **Python, pytest-playwright and the Page Object Model**, run against the public demo shop [saucedemo.com](https://www.saucedemo.com) (public demo credentials `standard_user` / `secret_sauce`).

## What it shows
- Page Object Model with a shared `BasePage`
- Reusable pytest fixtures (`conftest.py`) including a pre-authenticated `inventory_page`
- Environment-driven configuration (`.env` + `config.py`)
- Login (success/failure/locked/empty), cart, checkout and parametrized sorting tests
- Web-first assertions with auto-waiting (`expect`), no sleeps

## Structure
```
pages/        page objects (base, login, inventory, cart, checkout)
tests/        test modules (login, cart, checkout, sorting)
conftest.py   fixtures wiring page objects to the Playwright `page`
config.py     settings loaded from environment
.env.example  template for local overrides
pytest.ini    pytest/Playwright defaults
```

## Run
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env   # optional
pytest                    # headless
pytest --headed           # watch it run
pytest -m smoke           # smoke subset
```
Failures keep traces/screenshots when run with `--tracing retain-on-failure --screenshot only-on-failure`.

## CI
Badge above is a placeholder; wire it to your CI workflow once added.
