import pandas as pd
import pytest
from sbanalyst.infra.sb_client import StatsBombClient
from sbanalyst.infra.exceptions import (
    DataNotFoundError,
    InvalidParameterError,
    ExternalServiceError,
    RateLimitError,
)
from requests import exceptions as req_exc

# Patch sb functions
import sbanalyst.infra.sb_client as sb_client


class DummyResponse:
    def __init__(self, status_code):
        self.status_code = status_code


@pytest.mark.parametrize(
    "status,expected_exc",
    [
        (404, DataNotFoundError),
        (429, RateLimitError),
        (400, InvalidParameterError),
        (500, ExternalServiceError),
    ],
)
def test_http_errors_raise(status, expected_exc, monkeypatch):
    def fake_competitions():
        e = req_exc.HTTPError()
        e.response = DummyResponse(status)
        raise e

    monkeypatch.setattr(sb_client.sb, "competitions", fake_competitions)

    client = StatsBombClient(safe=False, verbose=False)
    with pytest.raises(expected_exc):
        client.competitions()


def test_connection_error(monkeypatch):
    def fake_matches(*args, **kwargs):
        raise req_exc.ConnectionError("network down")

    monkeypatch.setattr(sb_client.sb, "matches", fake_matches)

    client = StatsBombClient(safe=False, verbose=False)
    with pytest.raises(ExternalServiceError):
        client.matches(1, 2020)


def test_safe_mode_returns_empty(monkeypatch, capsys):
    def fake_events(*args, **kwargs):
        e = req_exc.HTTPError()
        e.response = DummyResponse(404)
        raise e

    monkeypatch.setattr(sb_client.sb, "events", fake_events)

    client = StatsBombClient(safe=True, verbose=True)
    df = client.events(123)
    captured = capsys.readouterr()
    assert isinstance(df, pd.DataFrame)
    assert "[SbAnalyst warning]" in captured.out


def test_lineups_safe(monkeypatch):
    def fake_lineups(*args, **kwargs):
        raise req_exc.Timeout("timed out")

    monkeypatch.setattr(sb_client.sb, "lineups", fake_lineups)

    client = StatsBombClient(safe=True, verbose=False)
    result = client.lineups(1)
    assert result == {}
