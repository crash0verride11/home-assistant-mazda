"""Tests for the OAuth token bridge in ``api.py``."""

from unittest.mock import AsyncMock, MagicMock

from custom_components.mazda_cs.api import MazdaAuth


async def test_mazda_auth_logs_token_state_only_when_token_changes(caplog) -> None:
    """Per-request calls must not log the token state every time."""
    oauth_session = MagicMock(async_ensure_token_valid=AsyncMock())
    oauth_session.token = {"access_token": "a", "expires_at": 100.0}
    auth = MazdaAuth(oauth_session)

    with caplog.at_level("DEBUG", logger="custom_components.mazda_cs.api"):
        assert await auth.async_get_access_token() == "a"
        assert await auth.async_get_access_token() == "a"
        oauth_session.token = {"access_token": "b", "expires_at": 200.0}
        assert await auth.async_get_access_token() == "b"

    assert caplog.text.count("Token state") == 2
    assert oauth_session.async_ensure_token_valid.await_count == 3
