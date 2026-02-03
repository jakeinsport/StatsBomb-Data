from sbanalyst.orchestrator.analyst import SbAnalyst

sb = SbAnalyst(verbose=True)

# ------------------------------------------------
# Team games in a single season
# ------------------------------------------------
barca_2020 = sb.teams.games_played_per_season(
    competition_id=11, season_id=90, team_name="Barcelona"  # La Liga  # 2020/2021      # noqa
)

print(barca_2020[["match_id", "match_date", "home_team", "away_team"]].head())


# ------------------------------------------------
# Team games across ALL seasons in competition
# ------------------------------------------------
barca_all = sb.teams.games_played_per_competition(competition_id=11, team_name="Barcelona")  # La Liga    # noqa   

print(f"Total games across seasons: {len(barca_all)}")
