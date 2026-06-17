"""
Shared test fixtures.

This conftest.py is automatically discovered by pytest and provides
fixtures available to all test files in the tests/ directory.

Key fixture:
- client: An async HTTP client that talks to the FastAPI app in-process
  (no real server needed — uses ASGI transport for speed).
"""

import pytest
from httpx import ASGITransport, AsyncClient

from app.main import api


@pytest.fixture
async def client():
    """
    Async test client fixture.

    Creates an httpx AsyncClient that sends requests directly to the
    FastAPI app via ASGI transport (in-process, no network involved).

    Usage in tests:
        async def test_something(client):
            response = await client.get("/api/v1/books")
    """
    # ASGITransport lets httpx talk to the ASGI app without starting a server
    transport = ASGITransport(app=api)
    # base_url is required by httpx but doesn't matter since we're in-process
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
