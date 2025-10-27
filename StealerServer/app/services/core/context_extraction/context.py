from repositories.core.models import Client, TeamConfig, Worker


class ClientContext:
    def __init__(self, team_config: TeamConfig, client: Client, worker: Worker) -> None:
        self.__team_config = team_config
        self.__client = client
        self.__worker = worker

    @property
    def team_config(self) -> TeamConfig:
        return self.__team_config

    @property
    def client(self) -> Client:
        return self.__client

    @property
    def worker(self) -> Worker:
        return self.__worker

