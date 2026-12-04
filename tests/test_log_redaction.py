"""Tests that account identifiers stay out of log output."""

import logging
from unittest.mock import AsyncMock, MagicMock

from custom_components.mazda_cs import (
    _check_service_permissions,
    _enable_all_notify_settings,
)
from custom_components.mazda_cs.diagnostics import TO_REDACT_INFO

VIN = "JM1TESTVIN0001234"


async def test_permission_warnings_show_only_vin_tail(caplog) -> None:
    """Missing-permission warnings name the vehicle by the VIN's last 4 only."""
    client = MagicMock()
    client.get_available_service = AsyncMock(
        return_value={"vehicleStatusAlert": 0, "healthReports": 0, "remoteControl": 0}
    )

    with caplog.at_level(logging.DEBUG):
        result = await _check_service_permissions(client, [{"id": 1, "vin": VIN}])

    assert result == (False, False)
    warnings = [r for r in caplog.records if r.levelno == logging.WARNING]
    assert len(warnings) == 3
    assert all("…1234" in r.getMessage() for r in warnings)
    assert VIN not in caplog.text


async def test_failed_permission_check_shows_only_vin_tail(caplog) -> None:
    """A failed getAvailableService names the vehicle like the other warnings."""
    client = MagicMock()
    client.get_available_service = AsyncMock(side_effect=Exception("boom"))

    await _check_service_permissions(client, [{"id": 201106933, "vin": VIN}])

    assert "…1234" in caplog.text
    assert VIN not in caplog.text
    assert "201106933" not in caplog.text


async def test_notify_settings_logs_only_vin_tail(caplog) -> None:
    """The notify-settings debug lines do not print the full VIN."""
    client = MagicMock()
    client.get_notify_setting = AsyncMock(return_value={"remoteControl": 1})

    with caplog.at_level(logging.DEBUG):
        await _enable_all_notify_settings(client, [{"id": 1, "vin": VIN}])

    assert "…1234" in caplog.text
    assert VIN not in caplog.text


def test_diagnostics_redact_client_info() -> None:
    """B2C client_info encodes the user's object id and is redacted."""
    assert "client_info" in TO_REDACT_INFO
