"""
Meta router — operational/infrastructure endpoints.

These endpoints are for monitoring and health checks, not business logic.
Typically consumed by load balancers, k8s probes, or uptime monitors.
"""

from fastapi import APIRouter

# Create router for meta/operational endpoints
meta_router = APIRouter(prefix="/meta", tags=["meta"])


@meta_router.get(
    "/health",
    name="Health Check",
    summary="Service health check",
    description="Returns service health status",
    operation_id="healthCheck",
)
async def health():
    """
    Health check endpoint.

    Returns 200 with {"status": "ok"} if the service is running.
    Used by load balancers and container orchestrators (k8s liveness probe).
    """
    return {"status": "ok"}
