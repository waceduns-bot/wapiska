import random

from repositories.core.connector import SqlQuery
from repositories.core.repository import Repository
from repositories.core.schemas import BuildKey


class BuildKeyRepository(Repository):
    async def get_worker_build_keys(self, telegram_id: int, country_names: list[str]) -> dict[str, list[BuildKey]]:
        keys = []
        for country in country_names:
            try:
                query = SqlQuery(
                    "SELECT value FROM build_keys WHERE worker_telegram_id = %s and country_name = %s",
                    (telegram_id, country)
                )
                value = await self._connector.fetch_one(query)
            except IndexError:
                value = await self.__generate_build_key_value()
                await self.__save_build_key(value, country, telegram_id)
            finally:
                keys.append(await self.__get_build_key(value))
        return {"build_keys": keys}

    async def __get_build_key(self, build_key_value: str) -> BuildKey:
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

    async def __save_build_key(self, value: str, country_name: str, worker_telegram_id: int) -> None:
        if not await self.__contains_build_key(value):
            query = SqlQuery(
                "INSERT INTO build_keys(value, country_name, worker_telegram_id) VALUES(%s, %s, %s);",
                (value, country_name, worker_telegram_id)
            )
            await self._connector.change(query)

    async def __generate_build_key_value(self) -> str:
        while True:
            value = f"{random.randint(0, 999)}.{random.randint(0, 999)}"
            if not await self.__contains_build_key(value):
                return value

    async def __contains_build_key(self, build_key_value: str) -> bool:
        query = SqlQuery("SELECT EXISTS(SELECT * FROM build_keys WHERE value = %s);", build_key_value)
        return await self._connector.fetch_one(query)
