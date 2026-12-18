class AppError(Exception):
    """Base class for domain errors. Knows nothing about HTTP."""

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class NotFoundError(AppError):
    pass


class ConflictError(AppError):
    pass
