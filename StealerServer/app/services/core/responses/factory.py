from app.models.simple import DecryptedModel
from app.services.core.responses.response import BuildInfo, Response
from app.services.core.responses.types import ResponseTypes

from repositories.implementations.all import AllRepositories


class ResponseFactory:
    def __init__(self, repositories: AllRepositories):
        self.__repositories = repositories

    async def create_response(self, model: DecryptedModel) -> Response:
        match model.type:
            case ResponseTypes.BUILD_INFO:
                return BuildInfo(self.__repositories, model.data)
            case _:
                self.__unknown_response_type(model)

    @staticmethod
    def __unknown_response_type(model: DecryptedModel) -> None:
        raise TypeError(f"Unknown response type: {model.type}, {model.data}")
