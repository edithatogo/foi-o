from __future__ import annotations

import importlib
import json
import sys
from datetime import UTC, date, datetime, timedelta, timezone

import pytest

from foi_o_nz import encoding


def test_meteorjson_module_not_found_fallback(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that encoding gracefully falls back to stdlib json when meteorjson is missing."""
    monkeypatch.setitem(sys.modules, "meteorjson", None)  # type: ignore[arg-type]

    importlib.reload(encoding)

    try:
        assert encoding.meteorjson is None

        data = {"b": 2, "a": 1}
        dumped = encoding.dumps_json(data, sort_keys=True)
        assert dumped in {'{"a": 1, "b": 2}', '{"a":1,"b":2}'}

        dumped_pretty = encoding.dumps_json(data, pretty=True, sort_keys=True)
        assert dumped_pretty == '{\n  "a": 1,\n  "b": 2\n}'

        dumped_no_sort = encoding.dumps_json(data, sort_keys=False)
        assert dumped_no_sort in {'{"b": 2, "a": 1}', '{"b":2,"a":1}'}

        loaded = encoding.loads_json(b'{"a": 1}')
        assert loaded == {"a": 1}

    finally:
        monkeypatch.undo()
        importlib.reload(encoding)


def test_dumps_json_with_meteorjson() -> None:
    """Test dumps_json with meteorjson available."""
    if encoding.meteorjson is None:
        pytest.skip("meteorjson is not installed")

    data = {"b": 2, "a": 1}

    dumped = encoding.dumps_json(data, sort_keys=True)
    assert dumped == '{"a":1,"b":2}'

    dumped_pretty = encoding.dumps_json(data, pretty=True, sort_keys=True)
    assert dumped_pretty == '{\n  "a": 1,\n  "b": 2\n}'

    dumped_no_sort = encoding.dumps_json(data, sort_keys=False)
    assert dumped_no_sort == '{"b":2,"a":1}'


def test_loads_json_with_meteorjson() -> None:
    """Test loads_json with meteorjson available."""
    if encoding.meteorjson is None:
        pytest.skip("meteorjson is not installed")

    loaded = encoding.loads_json(b'{"a": 1}')
    assert loaded == {"a": 1}


def test_loads_json_string_fallback(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test loads_json fallback with string input."""
    monkeypatch.setitem(sys.modules, "meteorjson", None)  # type: ignore[arg-type]
    importlib.reload(encoding)
    try:
        loaded = encoding.loads_json('{"a": 1}')
        assert loaded == {"a": 1}
    finally:
        monkeypatch.undo()
        importlib.reload(encoding)


def test_installed_backend_is_patched_module() -> None:
    assert encoding.meteorjson is not None
    assert encoding.meteorjson.__name__ == "meteorjson"


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (1e-5, "0.00001"),
        (1e-7, "1e-7"),
        (1e16, "1e+16"),
        (-0.0, "-0.0"),
        (float("nan"), "null"),
        (float("inf"), "null"),
        (float("-inf"), "null"),
        ("Māori Ω 😀\u2028\u2029\x00", '"Māori Ω 😀\u2028\u2029\\u0000"'),
        (
            datetime(2026, 12, 14, 1, 2, 3, tzinfo=UTC).replace(tzinfo=None),
            '"2026-12-14T01:02:03+00:00"',
        ),
        (datetime(2026, 12, 14, 1, 2, 3, tzinfo=UTC), '"2026-12-14T01:02:03+00:00"'),
        (
            datetime(
                2026, 12, 14, 1, 2, 3, 123456, tzinfo=timezone(timedelta(hours=5, minutes=30))
            ),
            '"2026-12-14T01:02:03.123456+05:30"',
        ),
        (date(2026, 12, 14), '"2026-12-14"'),
    ],
)
def test_installed_backend_preserves_legacy_scalar_bytes(value: object, expected: str) -> None:
    assert encoding.dumps_json(value) == expected


@pytest.mark.parametrize("payload", ['{"value":NaN}', '{"value":Infinity}', b'"\xff"', '"\\ud800"'])
def test_installed_backend_rejects_invalid_json(payload: str | bytes) -> None:
    with pytest.raises(json.JSONDecodeError):
        encoding.loads_json(payload)


def test_decoding_preserves_distinct_attacker_controlled_keys() -> None:
    # Published cache-collision regression from the upstream security disclosure.
    payload = '{"admin":false,"group:tkim2bobgfja6gmln7n":true}'
    assert encoding.loads_json(payload) == {"admin": False, "group:tkim2bobgfja6gmln7n": True}
    assert encoding.loads_json('{"admin":false}') == {"admin": False}
    assert encoding.loads_json('{"group:tkim2bobgfja6gmln7n":true}') == {
        "group:tkim2bobgfja6gmln7n": True
    }
