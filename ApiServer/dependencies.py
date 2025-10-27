from app.support.services.implementations import TeamService, WorkerService
from repositories.core.connector import SqlConnector

from repositories.implementations import (
    AllRepositories, BuildKeyRepository, CountryRepository,
    TeamRepository, WorkerRepository
)


class Dependencies:
    __connector = SqlConnector()

    __build_key_repository = BuildKeyRepository(__connector)
    __country_repository = CountryRepository(__connector)
    __worker_repository = WorkerRepository(__connector)
    __team_repository = TeamRepository(__connector)

    __all_repositories = AllRepositories(
        __build_key_repository, __country_repository,
        __team_repository, __worker_repository
    )

    __team_service = TeamService(__team_repository)
    __worker_service = WorkerService(__all_repositories)

    @staticmethod
    def get_team_service() -> TeamService:
        return Dependencies.__team_service

    @staticmethod
    def get_worker_service() -> WorkerService:
        return Dependencies.__worker_service
