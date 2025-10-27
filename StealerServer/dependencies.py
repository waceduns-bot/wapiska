from app.services.implementations.client_events import ClientEventService
from app.services.implementations.responses import ResponseService
from app.support.encryption.json_crypto import JsonCrypto

from repositories.core.connector import SqlConnector
from repositories.implementations.all import AllRepositories
from repositories.implementations.build_keys import BuildKeyRepository
from repositories.implementations.clients import ClientRepository
from repositories.implementations.teams import TeamRepository
from repositories.implementations.workers import WorkerRepository


class Dependencies:
    __crypto = JsonCrypto()
    __connector = SqlConnector()

    __build_key_repository = BuildKeyRepository(__connector)
    __client_repository = ClientRepository(__connector)
    __worker_repository = WorkerRepository(__connector)
    __team_repository = TeamRepository(__connector)

    __all_repositories = AllRepositories(
        __build_key_repository, __client_repository,
        __team_repository, __worker_repository
    )

    __client_event_service = ClientEventService(__all_repositories, __crypto)
    __response_service = ResponseService(__all_repositories, __crypto)

    @staticmethod
    def get_client_event_service() -> ClientEventService:
        return Dependencies.__client_event_service

    @staticmethod
    def get_response_service() -> ResponseService:
        return Dependencies.__response_service
