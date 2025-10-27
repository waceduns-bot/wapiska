import aiopg

from aiopg import Pool, Connection, Cursor
from typing import Any


class SqlQuery:
    def __init__(
            self,
            value: str,
            data: tuple | dict | int | float | str | bool = None
    ) -> None:
        self.__value = value
        self.__data = data

    @property
    def value(self) -> str:
        return self.__value

    @property
    def initial_data(self) -> tuple | dict | int | float | str | bool:
        return self.__data

    @property
    def converted_data(self) -> tuple | None:
        if isinstance(self.__data, tuple) or self.__data is None:
            return self.__data
        else:
            return (self.__data,)


class SqlConnector:
    def __init__(self) -> None:
        self.__pool: Pool = None

    async def change(self, query: SqlQuery) -> None:
        await self.__execute(query, need_fetch=False)

    async def fetch_one(self, query: SqlQuery) -> dict | int | float | str | bool | None:
        result = await self.__execute(query)
        return result[0][0]

    async def fetch_one_tuple(self, query: SqlQuery) -> list[Any]:
        result = await self.__execute(query)
        return result[0]

    async def fetch_all_tuples(self, query: SqlQuery) -> list[list[Any]]:
        return await self.__execute(query)

    async def __init_pool(self) -> None:
        if self.__pool is not None:
            return
        self.__pool = await aiopg.create_pool(
            host="85.192.56.180", user="admin",
            database="postgres", password="supermegapasswrd2",
        )

    async def __execute(self, query: SqlQuery, need_fetch: bool = True) -> list[Any] | None:
        await self.__init_pool()
        try:
            async with self.__pool.acquire() as connection:
                connection: Connection
                async with connection.cursor() as cursor:
                    cursor: Cursor
                    await cursor.execute(query.value, query.converted_data)
                    return await cursor.fetchall() if need_fetch else None
        except Exception as error:
            print(f"Ошибка запроса: '{query.value}'. Подробнее: '{error}'.")

