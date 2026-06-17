"""
Application configuration module.

Uses pydantic-settings to load configuration from environment variables.
All env vars are prefixed with "APP_" (e.g. APP_PORT=8000).

For local development, copy local.env.sample to local.env and source it,
or export variables directly in your shell.
"""

from pydantic_settings import BaseSettings


class AppConfig(BaseSettings):
    """
    Central application configuration.

    Each field maps to an environment variable prefixed with APP_.
    Example: APP_PORT=8000 sets self.PORT = 8000
    """

    # OpenAPI metadata — shown in Swagger UI (/docs)
    APP_TITLE: str = "Books API"
    APP_DESCRIPTION: str = "A simple book management API"
    APP_VERSION: str = "0.1.0"

    # API versioning — all routers are mounted under this prefix
    API_ROUTER_PATH_PREFIX: str = "/api/v1"

    # Server binding configuration
    HOST: str = "0.0.0.0"  # 0.0.0.0 = listen on all interfaces
    PORT: int = 3000

    # CORS — list of allowed origins (use specific domains in production)
    CORS_ALLOWED_ORIGINS: list[str] = ["*"]

    # model_config tells pydantic-settings to strip "APP_" prefix from env vars
    model_config = {"env_prefix": "APP_"}


# Singleton instance — import this wherever config is needed
appcfg = AppConfig()
