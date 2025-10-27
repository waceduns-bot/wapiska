from app.support.schemas.incoming import (
    WorkerBasicDataUpdating, NewWorkerRegistration, WorkerWebViewUrlChanging
)

from app.support.schemas.outgoing import WorkerAdditionalData, WorkerExistence

from fastapi import APIRouter, Depends
from dependencies import Dependencies, WorkerService
from typing import Annotated


service_dependence = Annotated[WorkerService, Depends(Dependencies.get_worker_service)]
router = APIRouter(prefix="/worker", tags=["worker"])


@router.get("/exists/{telegram_id}")
async def worker_exists(telegram_id: int, service: service_dependence) -> WorkerExistence:
    return await service.worker_exists(telegram_id)


@router.get("/getAdditionalData/{telegram_id}")
async def get_worker_additional_data(telegram_id: int, service: service_dependence) -> WorkerAdditionalData:
    return await service.get_worker_additional_data(telegram_id)


@router.post("/registerNew")
async def register_new_worker(model: NewWorkerRegistration, service: service_dependence) -> None:
    await service.register_new_worker(model)


@router.post("/updateBasicData")
async def update_worker_basic_data(model: WorkerBasicDataUpdating, service: service_dependence) -> None:
    await service.update_worker_basic_data(model)


@router.post("/changeWebViewUrl")
async def change_worker_web_view_url(model: WorkerWebViewUrlChanging, service: service_dependence) -> None:
    await service.change_worker_web_view_url(model)
