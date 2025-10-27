from api.schemas.incoming import WorkerExistence, WorkerAdditionalData, AllTeamNames

from api.schemas.outgoing import (
    NewWorkerRegistration, WorkerBasicDataUpdating, WorkerWebViewUrlChanging
)

from api.types import Prefix, Host, AiohttpClient


class ApiClient:
    _HOSTS = [
        Host("85.192.56.180", 301) #ВСЕ СУЩЕСТВУЮЩИЕ СЕРВЕРА (ЧЕРЕЗ ЗАПЯТУЮ) Host(1,2), Host(3,4)
    ]

    def __init__(self):
        self.__current_host_index = 0

    @property
    def __current_host(self) -> Host:
        return self._HOSTS[self.__current_host_index]

    async def get_all_team_names(self) -> AllTeamNames:
        response_data = await self.__get_from_server(
            Prefix.TEAM, "getAllNames"
        )
        return AllTeamNames(**response_data)

    async def worker_exists(self, telegram_id: int) -> WorkerExistence:
        response_data = await self.__get_from_server(
            Prefix.WORKER, f"exists/{telegram_id}",
        )
        return WorkerExistence(**response_data)

    async def get_worker_additional_data(self, telegram_id: int) -> WorkerAdditionalData:
        response_data = await self.__get_from_server(
            Prefix.WORKER, f"getAdditionalData/{telegram_id}"
        )
        return WorkerAdditionalData(**response_data)

    async def register_new_worker(
            self, team_name: str, telegram_id: int, name: str, username: str | None
    ) -> None:
        body = NewWorkerRegistration(telegram_id, team_name, name, username)
        await self.__post_to_server(
            Prefix.WORKER, "registerNew", body.json
        )

    async def update_worker_basic_data(self, telegram_id: int, name: str, username: str) -> None:
        body = WorkerBasicDataUpdating(telegram_id, name, username)
        await self.__post_to_server(
            Prefix.WORKER, "updateBasicData", body.json
        )

    async def change_worker_web_view_url(self, telegram_id: int, web_view_url: str) -> None:
        body = WorkerWebViewUrlChanging(telegram_id, web_view_url)
        await self.__post_to_server(
            Prefix.WORKER, "changeWebViewUrl", body.json
        )

    def __change_host(self):
        self.__current_host_index = (self.__current_host_index + 1) % len(self._HOSTS)

    async def __get_from_server(self, prefix: str, api_method: str) -> dict:
        for _ in range(len(self._HOSTS)):
            url = self.__current_host.api_url(prefix, api_method)
            try:
                return await AiohttpClient().get(url)
            except Exception as e:
                print(f"Ошибка при обращении к API-серверу: {e}.")
                self.__change_host()
        raise ValueError(f"Ни один сервер не ответил по запросу: {prefix}/{api_method}.")

    async def __post_to_server(self, prefix: str, api_method: str, json: dict) -> None:
        for _ in range(len(self._HOSTS)):
            url = self.__current_host.api_url(prefix, api_method)
            try:
                await AiohttpClient().post(url, json)
                return
            except Exception as e:
                print(f"Ошибка при обращении к API-серверу: {e}.")
                self.__change_host()
        raise ValueError(f"Ни один сервер не ответил по запросу: {prefix}/{api_method}.")


api_client = ApiClient()
