"""
Application lifespan manager.

This module defines startup and shutdown logic using FastAPI's lifespan
context manager pattern. Everything before `yield` runs at startup,
everything after `yield` runs at shutdown.

Use this to:
- Initialize database connection pools
- Warm caches or load ML models into memory
- Start background workers
- Gracefully close connections on shutdown
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.log import setup_logging

# Create a logger for this module (will use "app.api.lifespan" as name)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    FastAPI lifespan context manager.

    Code before yield = startup (runs once when server starts)
    Code after yield  = shutdown (runs once when server stops)
    """
    # === STARTUP PHASE ===
    # Configure structured logging from logging.yaml
    setup_logging()
    logger.info("Starting up...")

    # TODO: Add startup tasks here, e.g.:
    # await database.connect()
    # cache.initialize()
    # model = load_ml_model()

    yield  # App is running and serving requests during this time

    # === SHUTDOWN PHASE ===
    logger.info("Shutting down...")

    # TODO: Add cleanup tasks here, e.g.:
    # await database.disconnect()
    # cache.close()
