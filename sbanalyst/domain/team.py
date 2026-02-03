import pandas as pd  # type: ignore
from sbanalyst.infra.logger import get_logger

log = get_logger("domain.team")


class TeamStats:
    def __init__(self, client, verbose: bool = True):
        self.client = client
        self.verbose = verbose

    # -------------------------------
    # Games played in one season
    # -------------------------------
    def games_played_per_season(
        self, competition_id: int, season_id: int, team_name: str
    ) -> pd.DataFrame:

        log.info(
            "team games per season | team=%s comp=%s season=%s",
            team_name,
            competition_id,
            season_id,
        )

        matches = self.client.matches(competition_id=competition_id, season_id=season_id)  # noqa

        df = matches[
            (matches["home_team"] == team_name) | (matches["away_team"] == team_name)   # noqa
        ].copy()

        df["season_id"] = season_id
        return df

    # -------------------------------
    # Games played in competition (all seasons)
    # -------------------------------
    def games_played_per_competition(
        self, competition_id: int, team_name: str
    ) -> pd.DataFrame:

        log.info(
            "team games per competition | team=%s comp=%s",
            team_name,
            competition_id,
        )
        comps = self.client.competitions()
        season_ids = comps[comps["competition_id"] == competition_id][
            "season_id"
        ].unique()

        frames = []

        for sid in season_ids:
            df = self.games_played_per_season(competition_id, sid, team_name)
            if not df.empty:
                frames.append(df)

        return (
            pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
        )  # noqa
