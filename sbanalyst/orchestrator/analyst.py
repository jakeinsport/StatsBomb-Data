from sbanalyst.infra.sb_client import StatsBombClient
from sbanalyst.domain.player import PlayerStats
from sbanalyst.domain.team import TeamStats
from sbanalyst.infra.logger import get_logger

log = get_logger("orchestrator.analyst")


class SbAnalyst:
    """
    High-level, user-facing orchestrator for football analytics.

    This is the only class most users should ever interact with.
    """

    def __init__(self, verbose: bool = True):
        """
        Parameters
        ----------
        verbose : bool
            If True, print human-readable summaries.
        """
        log.info("Initializing SbAnalyst | verbose=%s", verbose)
        self.verbose = verbose
        self.verbose = verbose

        # Shared infrastructure
        log.info("Initializing StatsBombClient")
        self.client = StatsBombClient()

        # Domain modules (dependency-injected)
        log.info("Initializing PlayerStats module")
        self.players = PlayerStats(self.client, verbose)
        log.info("Initializing TeamStats module")
        self.teams = TeamStats(self.client, verbose)
