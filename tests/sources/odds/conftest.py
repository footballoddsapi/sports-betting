"""Fixtures of the odds source tests."""

import pytest

from sportsbet.sources import FootballOddsApiOddsSource, OddsApiOddsSource


@pytest.fixture
def odds_api(monkeypatch: pytest.MonkeyPatch) -> OddsApiOddsSource:
    """An odds source whose key is read from the environment, never fetched."""
    monkeypatch.setenv('ODDS_API_KEY', 'secret-key')
    return OddsApiOddsSource(key_env='ODDS_API_KEY')


@pytest.fixture
def football_odds_api(monkeypatch: pytest.MonkeyPatch) -> FootballOddsApiOddsSource:
    """An odds source of two bookmakers whose key is read from the environment, never fetched."""
    monkeypatch.setenv('FOOTBALL_ODDS_API_KEY', 'secret-key')
    return FootballOddsApiOddsSource(key_env='FOOTBALL_ODDS_API_KEY', providers=['bet365', 'kambi'])
