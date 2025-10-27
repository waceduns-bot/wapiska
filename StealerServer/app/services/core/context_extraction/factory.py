from app.services.core.events.core.types import EventTypes

from app.services.core.context_extraction.strategies import (
    ClientContextExtractionStrategy, RepositoryContextExtraction, AutomaticContextExtraction
)

from repositories.implementations.all import AllRepositories


class ClientContextExtractionStrategyFactory:
    def __init__(self, repositories: AllRepositories) -> None:
        self.__repositories = repositories

    def create_strategy(self, model_type: str) -> ClientContextExtractionStrategy:
        match model_type:
            case EventTypes.ON_PHONE_NUMBER_INTERCEPTED:
                return RepositoryContextExtraction(self.__repositories)
            case _:
                return AutomaticContextExtraction(self.__repositories)
