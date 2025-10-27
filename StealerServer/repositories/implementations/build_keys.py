from repositories.core.connector import SqlQuery
from repositories.core.repository import Repository
from repositories.core.models import BuildKey


class BuildKeyRepository(Repository):
    async def get_build_key(self, build_key_value: str) -> BuildKey:
        query = SqlQuery(
            "SELECT country_name, worker_telegram_id FROM build_keys WHERE value = %s;", build_key_value
        )
        repository_data = await self._connector.fetch_one_tuple(query)
        data = {
            "value": build_key_value,
            "country_name": repository_data[0],
            "worker_telegram_id": repository_data[1]
        }
        return BuildKey(**data)
