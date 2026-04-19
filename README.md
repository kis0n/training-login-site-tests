# Training Login Site Tests

Python UI tests for the training login site.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install
```

## Run

```bash
pytest
```

## Run with browser window

```bash
pytest --headed
```
