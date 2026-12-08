"""Tests for serving and registering the remote dashboard card."""

from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from custom_components.robovac import frontend
from custom_components.robovac.frontend import (
    CARD_PATH,
    CARD_URL,
    DATA_FRONTEND_REGISTERED,
    async_register_frontend,
)


def _hass() -> MagicMock:
    hass = MagicMock()
    hass.data = {}
    hass.http.async_register_static_paths = AsyncMock()
    return hass


def test_card_file_is_shipped() -> None:
    assert CARD_PATH.is_file()
    assert CARD_PATH.suffix == ".js"
    assert "customElements.define(CARD_TAG" in CARD_PATH.read_text(encoding="utf-8")


@pytest.mark.asyncio
async def test_registers_card_once() -> None:
    hass = _hass()
    with patch.object(
        frontend, "async_get_integration", AsyncMock(return_value=SimpleNamespace(version="9.9.9"))
    ), patch("homeassistant.components.frontend.add_extra_js_url") as add_js:
        await async_register_frontend(hass)
        await async_register_frontend(hass)

    hass.http.async_register_static_paths.assert_awaited_once()
    (config,) = hass.http.async_register_static_paths.await_args.args[0]
    assert config.url_path == CARD_URL
    assert config.path == str(CARD_PATH)
    add_js.assert_called_once_with(hass, f"{CARD_URL}?v=9.9.9")
    assert hass.data[DATA_FRONTEND_REGISTERED] is True


@pytest.mark.asyncio
async def test_registration_failure_does_not_raise() -> None:
    hass = _hass()
    hass.http.async_register_static_paths.side_effect = RuntimeError("no http")
    with patch("homeassistant.components.frontend.add_extra_js_url") as add_js:
        await async_register_frontend(hass)

    add_js.assert_not_called()
    assert DATA_FRONTEND_REGISTERED not in hass.data
