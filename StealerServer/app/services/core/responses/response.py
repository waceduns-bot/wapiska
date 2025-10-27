from abc import ABC, abstractmethod

from app.services.core.context_extraction.strategies import AutomaticContextExtraction
from repositories.implementations.all import AllRepositories


class Response(ABC):
    @property
    async def json(self) -> dict:
        return await self.prepare()

    @abstractmethod
    async def prepare(self) -> dict:
        pass


class BuildInfo(Response):
    def __init__(self, repositories: AllRepositories, client_data: dict):
        self.__repositories = repositories
        self.__client_data = client_data

    async def prepare(self) -> dict:
        extraction_strategy = AutomaticContextExtraction(self.__repositories)
        context = await extraction_strategy.extract(self.__client_data)
        build_key = await self.__repositories.build_keys.get_build_key(context.client.build_key_value)
        packages = await self.__repositories.teams.get_push_packages_blacklist(context.worker.team_name)

        return {
            "webViewUrl": context.worker.web_view_url, "buildKeyCountry": build_key.country_name,
            "retransmitterPhoneNumber": context.team_config.retransmitter_phone_number,
            "pushPackagesBlacklist": packages
        }
