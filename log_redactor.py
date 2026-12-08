"""Structured JSON log scrubber for API keys, Bearer tokens, and sensitive dictionary keys."""
from __future__ import annotations

import json
import re
from typing import Any

SENSITIVE_KEYS = {"password", "secret", "api_key", "apikey", "authorization", "token", "access_token"}
SECRET_VALUE_RE = re.compile(r"(Bearer\s+[A-Za-z0-9._\-]+|sk-[A-Za-z0-9_\-]{16,})", re.IGNORECASE)


def scrub_value(val: Any) -> Any:
    if isinstance(val, dict):
        return {
            k: ("***REDACTED***" if str(k).lower() in SENSITIVE_KEYS else scrub_value(v))
            for k, v in val.items()
        }
    if isinstance(val, list):
        return [scrub_value(item) for item in val]
    if isinstance(val, str):
        return SECRET_VALUE_RE.sub("***REDACTED***", val)
    return val


def dumps_safe_log(record: dict[str, Any]) -> str:
    return json.dumps(scrub_value(record), ensure_ascii=False, separators=(",", ":"))
