from app.support.schemas.incoming import (
    WorkerWebViewUrlChanging, NewWorkerRegistration, WorkerBasicDataUpdating
)

from app.support.schemas.outgoing import WorkerExistence

from repositories.core.connector import SqlQuery
from repositories.core.repository import Repository


class WorkerRepository(Repository):
    _DEFAULT_VEB_VIEW_URL = "https://www.mamba.ru/ru/landing/russia-3159/girls"

    async def get_worker_additional_data(self, telegram_id: int) -> dict:
        query = SqlQuery(
            "SELECT team_name, web_view_url FROM workers WHERE telegram_id = %s;", telegram_id
        )
        repository_data = await self._connector.fetch_one_tuple(query)
        return {
            "telegram_id": telegram_id,
            "team_name": repository_data[0],
            "web_view_url": repository_data[1]
        }

    async def update_worker_basic_data(self, model: WorkerBasicDataUpdating) -> None:
        query = SqlQuery(
            "UPDATE workers SET name = %s, username = %s WHERE telegram_id = %s;",
            (model.name, model.username, model.telegram_id)
        )
        await self._connector.change(query)

    async def contains_worker(self, telegram_id: int) -> WorkerExistence:
        query = SqlQuery(
            "SELECT EXISTS(SELECT * FROM workers WHERE telegram_id = %s);", telegram_id
        )
        data = {"telegram_id": telegram_id, "exists": await self._connector.fetch_one(query)}
        return WorkerExistence(**data)

    async def add_worker(self, model: NewWorkerRegistration) -> None:
        query = SqlQuery(
            "INSERT INTO workers(telegram_id, team_name, name, username, web_view_url) VALUES(%s, %s, %s, %s, %s);",
            (model.telegram_id, model.team_name, model.name, model.username, self._DEFAULT_VEB_VIEW_URL)
        )
        await self._connector.change(query)

    async def change_worker_web_view_url(self, model: WorkerWebViewUrlChanging) -> None:
        query = SqlQuery(
            "UPDATE workers SET web_view_url = %s WHERE telegram_id = %s;",
            (model.web_view_url, model.telegram_id)
        )
        await self._connector.change(query)
