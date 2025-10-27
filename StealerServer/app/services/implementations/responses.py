from app.models.simple import EncryptedModel
from app.services.core.responses.factory import ResponseFactory
from app.support.encryption.json_crypto import JsonCrypto

from repositories.implementations.all import AllRepositories


class ResponseService:
    def __init__(
            self, repositories: AllRepositories,
            crypto: JsonCrypto
    ) -> None:
        self.__repositories = repositories
        self.__crypto = crypto

    async def get_data(self, model: EncryptedModel) -> EncryptedModel:
        try:
            decrypted_model = self.__crypto.decrypt(model.data)
            factory = ResponseFactory(self.__repositories)
            response = await factory.create_response(decrypted_model)

            response_data = await response.json
            return self.__crypto.encrypt(response_data)
        except Exception as error:
            print(f"Error processing response: {error}")

