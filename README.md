# json-log-redactor

Fast structured JSON log formatter that masks bearer tokens, API keys, and email fields.

## Overview

`json-log-redactor` is a small, zero-dependency Python 3.10+ module designed to drop cleanly into backend services, CLI pipelines, and LLM/API integrations without pulling heavy framework dependencies.

## Quickstart

Copy `log_redactor.py` into your project or install directly from source:

```bash
git clone https://github.com/uwoyapozu59-cell/json-log-redactor.git
cd json-log-redactor
python -m py_compile log_redactor.py
```

Import `log_redactor` in Python:

```python
import log_redactor
```

## Requirements

- Python 3.10 or newer (standard library only)

## License

Released under the [MIT License](./LICENSE).
