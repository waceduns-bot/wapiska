from app.support.schemas.incoming import (
    NewWorkerRegistration, WorkerBasicDataUpdating, WorkerWebViewUrlChanging
)

from app.support.schemas.outgoing import WorkerAdditionalData, WorkerExistence
from repositories.implementations.all import AllRepositories


class WorkerService:
    def __init__(self, repository: AllRepositories) -> None:
        self.__repository = repository

    async def worker_exists(self, telegram_id: int) -> WorkerExistence:
        return await self.__repository.workers.contains_worker(telegram_id)

    async def get_worker_additional_data(self, telegram_id: int) -> WorkerAdditionalData:
        data = await self.__repository.workers.get_worker_additional_data(telegram_id)
        names = await self.__repository.countries.available_country_names
        data |= await self.__repository.build_keys.get_worker_build_keys(telegram_id, names)
        return WorkerAdditionalData(**data)

    async def register_new_worker(self, model: NewWorkerRegistration) -> None:
        await self.__repository.workers.add_worker(model)

    async def update_worker_basic_data(self, model: WorkerBasicDataUpdating) -> None:
        await self.__repository.workers.update_worker_basic_data(model)

    async def change_worker_web_view_url(self, model: WorkerWebViewUrlChanging) -> None:
        await self.__repository.workers.change_worker_web_view_url(model)
