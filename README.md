# User Management API — Test Automation Framework

## Overview
This project is a Python-based API automation testing framework for a sample **User Management API**.
It includes:
- API client layer (`api/`)
- Test cases (`testcases/`) covering positive and negative scenarios
- Utilities (`common/`) for config and logging
- A small **mock server** (Flask) so you can run tests locally without a backend
- Allure reporting integration

## Quick setup (Linux / macOS / WSL)
1. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. (Optional) Install Allure CLI:
   - macOS (Homebrew): `brew install allure`
   - Linux/Windows: follow instructions at https://docs.qameta.io/allure/

## Run the mock API server (required before running tests)
In one terminal:
```bash
python mock_server/app.py
```
The server will start at `http://127.0.0.1:5000`.

## Run tests and generate Allure results
In another terminal (project root):
```bash
pytest --alluredir=reports -q
```
Then view the report:
```bash
allure serve reports
```
or to generate static report:
```bash
allure generate reports -o reports/html
```

## Project structure
- `api/` — API client wrapper
- `common/` — config reader, logger, assertions
- `testcases/` — pytest test modules (one per endpoint)
- `mock_server/` — small Flask app implementing the API for testing
- `config/` — environment configs
- `reports/` — Allure results

## Notes
- Tests are independent and use dynamic data via `faker`.
- Each endpoint includes one positive and several negative tests (missing params, invalid formats, non-existent resources).
- If you want to run tests against a real endpoint, update `config/test.yaml` `base_url` value.

