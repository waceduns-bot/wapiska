from repositories.core.connector import SqlQuery
from repositories.core.repository import Repository


class CountryRepository(Repository):
    @property
    async def available_country_names(self) -> list[str]:
        query = SqlQuery("SELECT name FROM countries;")
        return [i[0] for i in await self._connector.fetch_all_tuples(query)]
