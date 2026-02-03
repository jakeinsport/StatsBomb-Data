import pandas as pd
import pytest
from sbanalyst.domain.player import PlayerStats


class DummyClient:
    def __init__(self):
        self._events = pd.DataFrame(
            [
                {"match_id": 1, "player": "Messi", "action": "goal"},
                {"match_id": 1, "player": "Ronaldo", "action": "assist"},
            ]
        )
        self._matches = pd.DataFrame([{"match_id": 1}, {"match_id": 2}])
        self._lineups = {
            1: {
                "TeamA": pd.DataFrame({"player_name": ["Messi"]}),
                "TeamB": pd.DataFrame({"player_name": ["Ronaldo"]}),
            },
            2: {
                "TeamA": pd.DataFrame({"player_name": ["Xavi"]}),
                "TeamB": pd.DataFrame({"player_name": ["Iniesta"]}),
            },
        }
        self._competitions = pd.DataFrame(
            [
                {"competition_id": 10, "season_id": 2020},
                {"competition_id": 10, "season_id": 2021},
            ]
        )

    def events(self, match_id):
        return self._events[self._events["match_id"] == match_id]

    def matches(self, competition_id, season_id):
        return self._matches

    def lineups(self, match_id):
        return self._lineups[match_id]

    def competitions(self):
        return self._competitions


@pytest.fixture
def player_stats():
    return PlayerStats(DummyClient(), verbose=False)


def test_events_per_match(player_stats):
    df = player_stats.events_per_match(1, "Messi")
    assert len(df) == 1
    assert df.iloc[0]["action"] == "goal"


def test_games_played_per_season(player_stats):
    df = player_stats.games_played_per_season(10, 2020, "Messi")
    assert not df.empty
    assert df.iloc[0]["team"] == "TeamA"


def test_games_played_per_competition(player_stats):
    df = player_stats.games_played_per_competition(10, "Messi")
    assert "season_id" in df.columns
    assert df["season_id"].nunique() == 1 or 2
