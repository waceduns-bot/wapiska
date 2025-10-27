from app.support.schemas.incoming import TeamWorkStatusChanging
from app.support.schemas.outgoing import AllTeamNames, TeamWorkersTelegramId, TeamWorkStatus

from fastapi import APIRouter, Depends
from dependencies import Dependencies, TeamService
from typing import Annotated


service_dependence = Annotated[TeamService, Depends(Dependencies.get_team_service)]
router = APIRouter(prefix="/team", tags=["team"])


@router.get("/getAllNames")
async def get_all_team_names(service: service_dependence) -> AllTeamNames:
    return await service.get_all_team_names()


@router.get("/getWorkersTelegramId/{team_name}")
async def get_workers_telegram_id(team_name: str, service: service_dependence) -> TeamWorkersTelegramId:
    return await service.get_workers_telegram_id(team_name)


@router.get("/getWorkStatus/{team_name}")
async def get_work_status(team_name: str, service: service_dependence) -> TeamWorkStatus:
    return await service.get_work_status(team_name)


@router.post("/setWorkStatus")
async def set_work_status(model: TeamWorkStatusChanging, service: service_dependence) -> None:
    await service.set_work_status(model)
