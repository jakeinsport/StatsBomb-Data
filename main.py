import logging
from sbanalyst.orchestrator.analyst import SbAnalyst
from sbanalyst.infra.logger import get_logger, configure_logging

log = get_logger("main")

# syntax for using the logger
configure_logging(level=logging.INFO, log_to_console=True, log_to_file=True)


def run():
    user_sb = SbAnalyst(verbose=True)
    resp = user_sb.teams.games_played_per_season(
        competition_id=43, season_id=106, team_name="Argentina"
    )  # noqa  
    log.info(resp)
    print(resp)


if __name__ == "__main__":
    run()
