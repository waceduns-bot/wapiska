import aiohttp
from aiohttp import ClientError


class Prefix:
    WORKER = "worker"
    TEAM = "team"


class Host:
    def __init__(self, ip: str, port: int):
        self.__ip = ip
        self.__port = port

    def api_url(self, prefix: str, method_name: str) -> str:
        prefix = prefix[1::] if prefix[0] == "/" else prefix
        return "http://{}:{}/{}/{}".format(self.__ip, self.__port, prefix, method_name)


class AiohttpClient:
    def __init__(self):
        self.__session = aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=False))

    async def get(self, url: str) -> dict:
        try:
            async with self.__session.get(url, timeout=5) as response:
                if response.status == 200:
                    return await response.json()
                raise ClientError(f"Сервер ответил с ошибкой, статус: {response.status}.")
        finally:
            await self.__session.close()

    async def post(self, url: str, json: dict) -> None:
        try:
            async with self.__session.post(url, json=json, timeout=5) as response:
                if response.status != 200:
                    raise ClientError(f"Сервер ответил с ошибкой, статус: {response.status}.")
        finally:
            await self.__session.close()
