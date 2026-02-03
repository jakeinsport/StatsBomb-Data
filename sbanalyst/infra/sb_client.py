import pandas as pd     # type: ignore
from statsbombpy import sb  # type: ignore
from requests import exceptions as req_exc     # type: ignore

from sbanalyst.infra.cache import cache_result
from sbanalyst.infra.exceptions import (
    DataNotFoundError,
    InvalidParameterError,
    ExternalServiceError,
    RateLimitError,
)
from sbanalyst.infra.logger import get_logger

log = get_logger("infra.sb_client")


class StatsBombClient:
    """
        Thin wrapper around statsbombpy.
        Central point for:
        - caching
        - retries
        - mocking in tests
    """
    def __init__(self, safe: bool = True, verbose: bool = True):
        """
        safe=False (default): raise clean SbAnalyst exceptions
        safe=True: return empty DataFrame/dict and print readable warning
        """
        self.safe = safe
        self.verbose = verbose

    def _handle_error(self, e: Exception, context: str):
        log.warning("%s | %s", context, repr(e))
        msg = f"{context}. Original error: {e}"

        # statsbombpy uses requests under the hood
        if (
            isinstance(e, req_exc.HTTPError)
            and getattr(e, "response", None) is not None
        ):
            status = e.response.status_code

            if status == 404:
                friendly = (
                    f"{context}: resource not found (404). "
                    "This usually means you used a parameter that doesn't exist. "     # noqa
                    "Tip: call explorer.competitions() and use the exact parameters shown there."        # noqa
                )
                exc = DataNotFoundError(friendly)

            elif status == 429:
                exc = RateLimitError(f"{context}: rate limited (429). Try again later.")        # noqa

            elif 400 <= status < 500:
                exc = InvalidParameterError(
                    f"{context}: bad request ({status}). Check your IDs."
                )

            else:
                exc = ExternalServiceError(f"{context}: service error ({status}).")     # noqa

        elif isinstance(e, (req_exc.ConnectionError, req_exc.Timeout)):
            exc = ExternalServiceError(
                f"{context}: network issue (connection/timeout)."
            )

        else:
            exc = ExternalServiceError(msg)

        if self.safe:
            if self.verbose:
                log.info(f"[SbAnalyst warning] {exc}")
            return None  # caller decides fallback
        raise exc

    @cache_result
    def competitions(self) -> pd.DataFrame:
        try:
            log.info("fetch competitions")
            return sb.competitions()
        except Exception as e:
            fallback = self._handle_error(e, "Failed to fetch competitions")
            return pd.DataFrame() if fallback is None else fallback

    @cache_result
    def matches(self, competition_id: int, season_id: int) -> pd.DataFrame:
        try:
            log.info("fetch matches | competition_id=%s season_id=%s", competition_id, season_id)       # noqa
            return sb.matches(competition_id=competition_id, season_id=season_id)  # noqa
        except Exception as e:
            fallback = self._handle_error(
                e,
                f"Failed to fetch matches for competition_id={competition_id}, season_id={season_id}",  # noqa
            )
            return pd.DataFrame() if fallback is None else fallback

    @cache_result
    def events(self, match_id: int) -> pd.DataFrame:
        try:
            log.info("fetch events | match_id=%s", match_id)
            return sb.events(match_id=match_id)
        except Exception as e:
            fallback = self._handle_error(
                e, f"Failed to fetch events for match_id={match_id}"
            )
            return pd.DataFrame() if fallback is None else fallback

    @cache_result
    def lineups(self, match_id: int) -> dict:
        try:
            log.info("fetch lineups | match_id=%s", match_id)
            return sb.lineups(match_id=match_id)
        except Exception as e:
            fallback = self._handle_error(
                e, f"Failed to fetch lineups for match_id={match_id}"
            )
            return {} if fallback is None else fallback
