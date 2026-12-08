"""Registering the card in a real Home Assistant instance.

Needs the ``home-assistant-frontend`` package, which the default test
requirements don't install, so it is skipped without it.
"""

import pytest

pytest.importorskip("hass_frontend")

from homeassistant.setup import async_setup_component

from custom_components.robovac.frontend import CARD_PATH, CARD_URL, async_register_frontend


@pytest.mark.asyncio
async def test_card_is_served_and_loaded(hass, hass_client, enable_custom_integrations) -> None:
    assert await async_setup_component(hass, "http", {})
    assert await async_setup_component(hass, "frontend", {})
    await async_register_frontend(hass)

    client = await hass_client()
    resp = await client.get(CARD_URL)
    assert resp.status == 200
    assert await resp.text() == CARD_PATH.read_text(encoding="utf-8")

    from homeassistant.components.frontend import DATA_EXTRA_MODULE_URL
    urls = hass.data[DATA_EXTRA_MODULE_URL].urls
    assert any(u.startswith(CARD_URL + "?v=") for u in urls), urls
