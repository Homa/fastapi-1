"""
Logging configuration loader.

Reads logging.yaml and applies it via Python's dictConfig.
Called once at application startup (in lifespan.py).

To change log levels or add handlers (e.g. file, JSON for production),
edit logging.yaml — no code changes needed.
"""

import logging
import logging.config
from pathlib import Path

import yaml


def setup_logging() -> None:
    """Load logging configuration from the YAML file next to this module."""
    # Resolve the path relative to this file's location
    config_path = Path(__file__).parent / "logging.yaml"
    with open(config_path) as f:
        config = yaml.safe_load(f)
    # Apply the logging config to Python's logging system
    logging.config.dictConfig(config)
