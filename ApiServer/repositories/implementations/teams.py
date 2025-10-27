from app.support.schemas.incoming import TeamWorkStatusChanging
from app.support.schemas.outgoing import TeamWorkersTelegramId, TeamWorkStatus

from repositories.core.connector import SqlQuery
from repositories.core.repository import Repository


class TeamRepository(Repository):
    @property
    async def all_names(self) -> list[str]:
        query = SqlQuery("SELECT name FROM team_configs;")
        return [i[0] for i in await self._connector.fetch_all_tuples(query)]

    async def get_work_status(self, team_name: str) -> TeamWorkStatus:
        query = SqlQuery(
            "SELECT config['is_work_active'] FROM team_configs WHERE name = %s;", team_name
        )
        data = {"name": team_name, "is_work_active": await self._connector.fetch_one(query)}
        return TeamWorkStatus(**data)

    async def set_work_status(self, model: TeamWorkStatusChanging) -> None:
        parameter = "true" if model.is_work_active else "false"
        query = SqlQuery(
            "UPDATE team_configs SET config['is_work_active'] = %s WHERE name = %s",
            (parameter, model.name)
        )
        await self._connector.change(query)

    async def get_workers_telegram_id(self, team_name: str) -> TeamWorkersTelegramId:
        query = SqlQuery("SELECT telegram_id FROM workers WHERE team_name = %s;", team_name)
        repository_data = [i[0] for i in await self._connector.fetch_all_tuples(query)]
        data = {"name": team_name, "workers_telegram_id": repository_data}
        return TeamWorkersTelegramId(**data)
