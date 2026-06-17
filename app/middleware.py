"""
Middleware configuration module.

Middleware runs on every request/response cycle. Add new middleware here
(e.g. request logging, correlation IDs, rate limiting).

Middleware execution order: last added = first to process the request.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import AppConfig


def configure_middleware(api: FastAPI, config: AppConfig) -> FastAPI:
    """
    Apply all middleware to the FastAPI app.

    Currently includes:
    - CORS: Controls which origins/methods/headers are allowed for cross-origin requests.
             In production, replace ["*"] with specific frontend domains.
    """
    api.add_middleware(
        CORSMiddleware,
        # Which origins can make cross-origin requests
        allow_origins=config.CORS_ALLOWED_ORIGINS,
        # Allow cookies/auth headers in cross-origin requests
        allow_credentials=True,
        # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
        allow_methods=["*"],
        # Allow all headers (Authorization, Content-Type, etc.)
        allow_headers=["*"],
    )
    return api
