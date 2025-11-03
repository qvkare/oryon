class OryonError(Exception):
    """Base class for user-facing errors in Oryon."""


class ToolNotFoundError(OryonError):
    pass


class InvalidInputError(OryonError):
    pass


class BuildFailedError(OryonError):
    pass
