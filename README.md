# NemoClaw.AI

A lightweight Python utility library for data processing and validation.

## Project Structure

```
src/
  utils.py      - General utility functions
  validator.py  - Input validation helpers
tests/
  test_utils.py - Unit tests for utils
  test_validator.py - Unit tests for validator
```

## Setup

```bash
pip install -r requirements.txt
python -m pytest tests/
```

## Usage

```python
from src.utils import format_date, slugify
from src.validator import validate_email, validate_phone
```