from abc import ABC, abstractmethod

from app.models.complex import MandatoryClientInfo
from app.services.core.context_extraction.context import ClientContext

from repositories.core.models import Client, TeamConfig, Worker
from repositories.implementations.all import AllRepositories


class ClientContextExtractionStrategy(ABC):
    def __init__(self, repositories: AllRepositories) -> None:
        self._repositories = repositories

    async def extract(self, client_data: dict) -> ClientContext:
        try:
            client = await self.get_client(client_data)
            worker = await self.get_worker(client.build_key_value)
            config = await self.get_team_config(worker.team_name)
            return ClientContext(config, client, worker)
        except Exception as error:
            raise RuntimeError(f"Error getting client context: {error}")

    @abstractmethod
    async def get_client(self, client_data: dict) -> Client:
        pass

    async def get_worker(self, build_key_value: str) -> Worker:
        build_key = await self._repositories.build_keys.get_build_key(build_key_value)
        return await self._repositories.workers.get_worker(build_key.worker_telegram_id)

    async def get_team_config(self, team_name: str) -> TeamConfig:
        return await self._repositories.teams.get_config(team_name)


class AutomaticContextExtraction(ClientContextExtractionStrategy):
    async def get_client(self, client_data: dict) -> Client:
        model = MandatoryClientInfo(**client_data)
        data = {
            "id": model.clientId, "build_key_value": model.buildKeyValue,
            "build_version": model.buildVersion, "country_name": model.buildKeyCountry
        }
        return Client(**data)


class RepositoryContextExtraction(ClientContextExtractionStrategy):
    async def get_client(self, client_data: dict) -> Client:
        if "clientId" not in client_data.keys():
            raise KeyError(f"ClientData hasn't clientId, data: {client_data}")

        client_id = client_data["clientId"]
        return await self._repositories.clients.get_client(client_id)
