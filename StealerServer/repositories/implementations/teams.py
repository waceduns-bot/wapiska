from repositories.core.connector import SqlQuery
from repositories.core.repository import Repository
from repositories.core.models import TeamConfig


class TeamRepository(Repository):
    async def get_config(self, team_name: str) -> TeamConfig:
        query = SqlQuery(
            "SELECT config FROM team_configs WHERE name = %s;", team_name
        )
        repository_data = await self._connector.fetch_one(query)
        return TeamConfig(**repository_data)

    async def get_push_packages_blacklist(self, team_name: str) -> list[str]:
        query = SqlQuery(
            "SELECT packages FROM push_blacklists WHERE team_name = %s;", team_name
        )
        return await self._connector.fetch_one(query)
