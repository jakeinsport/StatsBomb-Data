class SbAnalystError(Exception):
    """
    Base exception for all SbAnalyst errors.
    """


class DataNotFoundError(SbAnalystError):
    """
    Raised when expected data is missing.
    Example:
    - 404s
    - player not found in any lineup
    - team not found in competition
    """


class InvalidParameterError(SbAnalystError):
    """
    Raised when user inputs are invalid.
    Example:
    - invalid competition_id
    - invalid season_id for competition
    """


class ExternalServiceError(SbAnalystError):
    """
    Raised when StatsBomb API fails or returns bad data.
    Example:
    - network errors, 5xx errors
    """


class RateLimitError(ExternalServiceError):
    """Raised on rate limit responses (429)."""
