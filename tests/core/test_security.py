from types import SimpleNamespace

import pytest
from fastapi import HTTPException

import api_host.core.security as security


@pytest.fixture
def configured_api_key(monkeypatch):
    settings = SimpleNamespace(
        api_host_api_key="test-secret-key"
    )

    monkeypatch.setattr(
        security,
        "get_settings",
        lambda: settings,
    )


def test_valid_api_key(configured_api_key):
    result = security.require_api_key("test-secret-key")

    assert result is None


def test_invalid_api_key(configured_api_key):
    with pytest.raises(HTTPException) as exc:
        security.require_api_key("wrong-key")

    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid or missing API key"


def test_missing_api_key(configured_api_key):
    with pytest.raises(HTTPException) as exc:
        security.require_api_key(None)

    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid or missing API key"