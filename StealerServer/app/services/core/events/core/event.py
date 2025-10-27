from abc import ABC, abstractmethod

from app.services.core.context_extraction.strategies import ClientContextExtractionStrategy
from app.support.notifier.log_creators.message_creator import LogMessageCreator
from app.support.notifier.sender import LogSender


class ClientEvent(ABC):
    def __init__(self, strategy: ClientContextExtractionStrategy, client_data: dict) -> None:
        self.__strategy = strategy
        self._client_data = client_data

    async def notify(self) -> None:
        creator, sender = await self.__create_log_creator_and_log_sender()
        await self.send_notification(creator, sender)

    @abstractmethod
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        pass

    async def __create_log_creator_and_log_sender(self) -> (LogMessageCreator, LogSender):
        context = await self.__strategy.extract(self._client_data)
        creator = LogMessageCreator(context.client, context.worker)
        sender = LogSender(context.team_config, context.worker.telegram_id)
        return creator, sender
