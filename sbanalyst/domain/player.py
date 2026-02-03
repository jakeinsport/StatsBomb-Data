import pandas as pd  # type: ignore
from sbanalyst.infra.logger import get_logger

log = get_logger("domain.player")


class PlayerStats:
    def __init__(self, client, verbose: bool = True):
        self.client = client
        self.verbose = verbose

    # -------------------------------
    # Events in a single match
    # -------------------------------
    def events_per_match(self, match_id: int, player_name: str) -> pd.DataFrame:  # noqa

        log.info(
            "player events per match | player=%s match_id=%s",
            player_name,
            match_id,
        )
        events = self.client.events(match_id=match_id)
        df = events[events["player"] == player_name]

        if self.verbose:
            log.info(f"{player_name} – Match {match_id}")
            log.info(f"Actions: {len(df)}")

        return df

    # -------------------------------
    # Games played in one season
    # -------------------------------
    def games_played_per_season(
        self, competition_id: int, season_id: int, player_name: str
    ) -> pd.DataFrame:

        log.info(
            "player games per season | player=%s comp=%s season=%s",
            player_name,
            competition_id,
            season_id,
        )
        matches = self.client.matches(competition_id=competition_id, season_id=season_id)  # noqa

        appearances = []

        for match_id in matches["match_id"]:
            lineups = self.client.lineups(match_id)

            for team, players in lineups.items():
                if player_name in players["player_name"].values:
                    appearances.append(
                        {
                            "match_id": match_id,
                            "team": team,
                            "season_id": season_id,
                        }  # noqa
                    )

        return pd.DataFrame(appearances)

    # -------------------------------
    # Games played in competition (all seasons)
    # -------------------------------
    def games_played_per_competition(
        self, competition_id: int, player_name: str
    ) -> pd.DataFrame:

        comps = self.client.competitions()
        season_ids = comps[comps["competition_id"] == competition_id][
            "season_id"
        ].unique()

        frames = []

        for sid in season_ids:
            df = self.games_played_per_season(competition_id, sid, player_name)
            if not df.empty:
                frames.append(df)

        return (
            pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
        )  # noqa
