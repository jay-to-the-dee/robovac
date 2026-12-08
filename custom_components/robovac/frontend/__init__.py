"""Serve and register the RoboVac remote dashboard card.

The card (``robovac-remote-card.js``) lives next to this file. It is served at
``/robovac_static/robovac-remote-card.js`` and added to the frontend as an
extra module, so it can be used in a dashboard as
``type: custom:robovac-remote-card`` without adding a dashboard resource by
hand.
"""

from __future__ import annotations

import logging
from pathlib import Path

from homeassistant.core import HomeAssistant
from homeassistant.loader import async_get_integration

from ..const import DOMAIN

_LOGGER = logging.getLogger(__name__)

CARD_FILENAME = "robovac-remote-card.js"
CARD_PATH = Path(__file__).parent / CARD_FILENAME
CARD_URL = f"/robovac_static/{CARD_FILENAME}"
DATA_FRONTEND_REGISTERED = f"{DOMAIN}_frontend_registered"


async def async_register_frontend(hass: HomeAssistant) -> None:
    """Serve the remote card and load it in the frontend, once per instance.

    A failure here is logged and otherwise ignored: the card is optional and
    must never stop the integration from setting up.
    """
    if hass.data.get(DATA_FRONTEND_REGISTERED):
        return

    try:
        from homeassistant.components.frontend import add_extra_js_url
        from homeassistant.components.http import StaticPathConfig

        await hass.http.async_register_static_paths(
            [StaticPathConfig(CARD_URL, str(CARD_PATH), True)]
        )
        integration = await async_get_integration(hass, DOMAIN)
        # The version busts browser caches when the integration is updated.
        add_extra_js_url(hass, f"{CARD_URL}?v={integration.version}")
    except Exception:  # pylint: disable=broad-except
        _LOGGER.warning(
            "Could not register the RoboVac remote card; the integration works "
            "without it",
            exc_info=True,
        )
        return

    hass.data[DATA_FRONTEND_REGISTERED] = True
