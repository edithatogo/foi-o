"""Fast JSON encoding helpers with a strict standard-library fallback."""

from __future__ import annotations

import json
from typing import Any

meteorjson: Any
try:  # pragma: no cover - depends on optional runtime wheel availability
    import meteorjson as _meteorjson
except ModuleNotFoundError:  # pragma: no cover - exercised only without meteorjson
    meteorjson = None
else:  # pragma: no cover - the normal installed-runtime path
    meteorjson = _meteorjson


def loads_json(data: str | bytes | bytearray) -> Any:
    """Load JSON using meteorjson when available, otherwise the stdlib parser."""
    if meteorjson is not None:
        return meteorjson.loads(data)
    if isinstance(data, bytes | bytearray):
        data = data.decode("utf-8")
    return json.loads(data)


def dumps_json(data: Any, *, pretty: bool = False, sort_keys: bool = True) -> str:
    """Dump JSON as UTF-8 text with deterministic defaults."""
    if meteorjson is not None:
        option = 0
        if sort_keys:
            option |= meteorjson.OPT_SORT_KEYS
        if pretty:
            option |= meteorjson.OPT_INDENT_2
        option |= meteorjson.OPT_NAIVE_UTC
        return meteorjson.dumps(data, option=option, default=str).decode("utf-8")
    return json.dumps(
        data, ensure_ascii=False, indent=2 if pretty else None, sort_keys=sort_keys, default=str
    )
