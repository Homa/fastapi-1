"""
Tests for the /meta endpoints.

Covers:
- GET /api/v1/meta/health — health check returns 200 with status ok
"""

import pytest


@pytest.mark.asyncio
async def test_health_check(client):
    """Health check should return 200 with {"status": "ok"}."""
    response = await client.get("/api/v1/meta/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
