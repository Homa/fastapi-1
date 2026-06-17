"""
Domain exception hierarchy and global exception handlers.

Architecture:
- AppError is the base class for all application-specific errors.
- Subclass it to create domain errors (NotFoundError, ValidationError, etc.).
- Each subclass defines its own status_code and default detail message.
- Routers can raise these directly or raise HTTPException for one-off cases.

Exception handlers (registered in main.py):
- app_error_handler: catches any AppError subclass → returns structured JSON
- unhandled_exception_handler: catch-all for unexpected errors → generic 500
  (intentionally vague to avoid leaking internals to clients)
"""

from fastapi import Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    """
    Base application error.

    All custom domain exceptions should inherit from this.
    Provides a consistent interface with status_code and detail message.
    """

    status_code: int = 500
    detail: str = "Internal server error"

    def __init__(self, detail: str | None = None, status_code: int | None = None):
        # Allow overriding defaults at instantiation time
        if detail:
            self.detail = detail
        if status_code:
            self.status_code = status_code
        super().__init__(self.detail)


class NotFoundError(AppError):
    """Raised when a requested resource does not exist (404)."""

    status_code = 404
    detail = "Resource not found"


class ValidationError(AppError):
    """Raised when input validation fails at the domain level (422)."""

    status_code = 422
    detail = "Validation failed"


async def unhandled_exception_handler(request: Request, exc: Exception):
    """
    Global catch-all for unexpected/unhandled exceptions.

    Returns a generic 500 response — never expose internal error details
    to the client (security best practice).
    """
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )


async def app_error_handler(request: Request, exc: AppError):
    """
    Handler for all AppError subclasses.

    Maps the exception's status_code and detail to a JSON response.
    This gives us a consistent error format across all endpoints.
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
    )
