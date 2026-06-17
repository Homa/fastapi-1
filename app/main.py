"""
Application entry point.

This module creates the FastAPI application instance, wires up middleware,
exception handlers, and registers all routers under a versioned API prefix.

Run directly:  python app/main.py
Run with uvicorn:  uvicorn app.main:api --reload
"""

import uvicorn
from fastapi import FastAPI

# Import routers from each API domain
from app.api.books.routers import books_router
from app.api.lifespan import lifespan
from app.api.meta.routers import meta_router

# Import centralized config singleton
from app.config import appcfg

# Import exception classes and their handler functions
from app.core.exceptions import AppError, app_error_handler, unhandled_exception_handler

# Import middleware configuration function
from app.middleware import configure_middleware

# Create the FastAPI application instance
# - title/description/version: appear in OpenAPI docs (Swagger UI)
# - lifespan: manages startup/shutdown lifecycle events
# - exception_handlers: maps exception types to response handlers
api = FastAPI(
    title=appcfg.APP_TITLE,
    description=appcfg.APP_DESCRIPTION,
    version=appcfg.APP_VERSION,
    lifespan=lifespan,
    exception_handlers={
        # Catch our custom AppError and return structured JSON
        AppError: app_error_handler,
        # Catch-all for any unhandled exception — returns generic 500
        Exception: unhandled_exception_handler,
    },
)

# Apply middleware (CORS, etc.) to the app
configure_middleware(api, appcfg)

# Register routers — each gets the shared versioned prefix (e.g. /api/v1)
# This means books_router's "/books" becomes "/api/v1/books"
api.include_router(books_router, prefix=appcfg.API_ROUTER_PATH_PREFIX)
api.include_router(meta_router, prefix=appcfg.API_ROUTER_PATH_PREFIX)

# Allow running directly with: python app/main.py
# Uses reload=True for development hot-reloading (never use in production)
if __name__ == "__main__":
    uvicorn.run("app.main:api", host=appcfg.HOST, port=appcfg.PORT, reload=True)
