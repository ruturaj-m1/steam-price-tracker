class SteamTrackerException(Exception):
    """Base exception."""


class SteamAPIFailure(SteamTrackerException):
    """Steam API failure."""


class InvalidGameError(SteamTrackerException):
    """Invalid Steam game."""


class EmailSendError(SteamTrackerException):
    """Email sending failed."""


class DatabaseError(SteamTrackerException):
    """Database operation failed."""


class PriceNotAvailableError(SteamTrackerException):
    """Price not available."""


class SeleniumFallbackError(SteamTrackerException):
    """UI fallback failed."""