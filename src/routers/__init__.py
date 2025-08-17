from fastapi import APIRouter

from src.routers.auth import router as router_auth


router = APIRouter(prefix="/api", tags=["API"])

router.include_router(router_auth)
