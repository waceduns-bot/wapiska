from app.support.encryption.json_crypto import JsonCrypto
from app.models.simple import EncryptedModel
from app.services.core.events.core.factory import ClientEventFactory

from fastapi import Request
from repositories.implementations.all import AllRepositories


class ClientEventService:
    def __init__(self, repositories: AllRepositories, crypto: JsonCrypto) -> None:
        self.__repositories = repositories
        self.__crypto = crypto

    async def handle_event(self, request: Request, model: EncryptedModel) -> None:
        try:
            decrypted_model = self.__crypto.decrypt(model.data)
            factory = ClientEventFactory(self.__repositories)
            event = await factory.create_event(request, decrypted_model)
            await event.notify()
        except Exception as error:
            print(f"Error processing event: {error}")
