"""The MSAL values on the sign-in URL the integration builds.

The app and device values themselves are pinned in pymatsuda's tests.
"""

import pytest
from homeassistant.core import HomeAssistant

from custom_components.mazda_cs.oauth import MazdaOAuth2Implementation

MSAL_PARAMS = {
    "x-app-name": "com.interrait.mymazda",
    "x-app-ver": "10.0.1",
    "x-client-SKU": "MSAL.Android",
    "x-client-Ver": "5.4.0",
    "x-client-OS": "36",
    "x-client-DM": "Pixel 9",
    "x-client-CPU": "arm64-v8a",
}


@pytest.mark.parametrize("region", ["MNAO", "MCI", "MME", "MJO", "MA"])
async def test_authorize_parameters(hass: HomeAssistant, region: str) -> None:
    """The sign-in URL carries the MSAL values."""
    data = MazdaOAuth2Implementation(hass, region).extra_authorize_data
    assert {key: data[key] for key in MSAL_PARAMS} == MSAL_PARAMS
