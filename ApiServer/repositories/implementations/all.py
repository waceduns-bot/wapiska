from repositories.implementations.build_keys import BuildKeyRepository
from repositories.implementations.countries import CountryRepository
from repositories.implementations.teams import TeamRepository
from repositories.implementations.workers import WorkerRepository


class AllRepositories:
    def __init__(
            self,
            build_key_repository: BuildKeyRepository,
            country_repository: CountryRepository,
            team_repository: TeamRepository,
            worker_repository: WorkerRepository
    ) -> None:
        self.__build_key_repository = build_key_repository
        self.__country_repository = country_repository
        self.__team_repository = team_repository
        self.__worker_repository = worker_repository

    @property
    def build_keys(self) -> BuildKeyRepository:
        return self.__build_key_repository

    @property
    def countries(self) -> CountryRepository:
        return self.__country_repository

    @property
    def teams(self) -> TeamRepository:
        return self.__team_repository

    @property
    def workers(self) -> WorkerRepository:
        return self.__worker_repository
