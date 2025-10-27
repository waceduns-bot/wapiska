import aiohttp

from aiohttp import ClientError
from repositories.core.models import Worker


class IpApi:
    _URL = "https://ipgeolocation.abstractapi.com/v1/?api_key=417a3ca80af845eb91dc8fa4b8f9d53e&ip_address={}"

    @staticmethod
    async def geo_of(ip: str) -> str:
        return "не определено"
        try:
            url = IpApi._URL.format(ip)
            response_data = await IpApi.AioClient().get(url)
            return f"{response_data['flag']['emoji']}{response_data['country']}, {response_data['city']}"
        except Exception as e:
            return "не определено"

    class AioClient:
        def __init__(self) -> None:
            self.__session = aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=False))

        async def get(self, url: str) -> dict:
            try:
                async with self.__session.get(url, timeout=3) as response:
                    if response.status == 200:
                        return await response.json()
                    raise ClientError(f"Server responded with error, code: {response.status}")
            finally:
                await self.__session.close()


class Formatter:
    @staticmethod
    def get_pattern(name: str) -> str:
        with open(f"app/support/notifier/log_creators/patterns/{name}", "r", encoding="UTF-8") as f:
            return f.read()

    @staticmethod
    def add_flag_to_country(country: str) -> str:
        flag = "🏳️"
        flags = {"RU": "🇷🇺", "UZ": "🇺🇿", "TJ": "🇹🇯"}
        if country in flags:
            flag = flags[country]
        return f"{flag}{country}"

    @staticmethod
    def create_worker_info_line(worker: Worker) -> str:
        username = f"отсутствует" if worker.username is None else f"@{worker.username}"
        return f"{worker.name} ({username})"

    @staticmethod
    def create_sim_slot_id(sim_slot_index: int) -> int:
        return "не определено" if sim_slot_index == -1 else sim_slot_index + 1

    @staticmethod
    def list_to_text(some_list: list[str]) -> str:
        match len(some_list):
            case 0:
                return "не определено"
            case _:
                return ", ".join(some_list)
