from repositories.core.connector import SqlQuery
from repositories.core.repository import Repository
from repositories.core.models import Worker


class WorkerRepository(Repository):
    async def get_worker(self, telegram_id: int) -> Worker:
        query = SqlQuery(
            "SELECT name, username, team_name, web_view_url FROM workers WHERE telegram_id = %s", telegram_id
        )
        repository_data = await self._connector.fetch_one_tuple(query)
        data = {
            "telegram_id": telegram_id,
            "name": repository_data[0], "username": repository_data[1],
            "team_name": repository_data[2], "web_view_url": repository_data[3]
        }
        return Worker(**data)
