from app.support.routing import workers, teams
from fastapi import APIRouter


def get_all_routers() -> APIRouter:
    router = APIRouter()
    router.include_router(teams.router)
    router.include_router(workers.router)
    return router
