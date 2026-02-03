from sbanalyst.orchestrator.analyst import SbAnalyst

sb = SbAnalyst()

df = sb.players.games_played_per_competition(
    competition_id=43, player_name="Lionel Messi"
)

print(df.head())
