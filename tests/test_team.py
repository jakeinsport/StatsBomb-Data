import pandas as pd
import pytest   # noqa: F401
from sbanalyst.domain.team import TeamStats


class DummyClient:
    def __init__(self):
        self._matches = pd.DataFrame(
            [
                {"match_id": 1, "home_team": "Barcelona", "away_team": "Madrid"},       # noqa: E501
                {"match_id": 2, "home_team": "Chelsea", "away_team": "Barcelona"},      # noqa: E501
            ]
        )
        self._competitions = pd.DataFrame(
            [
                {"competition_id": 10, "season_id": 2020},
                {"competition_id": 10, "season_id": 2021},
            ]
        )

    def matches(self, competition_id, season_id):
        return self._matches

    def competitions(self):
        return self._competitions


@pytest.fixture
def team_stats():
    return TeamStats(DummyClient(), verbose=False)


def test_games_played_per_season(team_stats):
    df = team_stats.games_played_per_season(10, 2020, "Barcelona")
    assert len(df) == 2
    assert all(df["season_id"] == 2020)


def test_games_played_per_competition(team_stats):
    df = team_stats.games_played_per_competition(10, "Barcelona")
    assert "season_id" in df.columns
    assert df["match_id"].nunique() == 2
