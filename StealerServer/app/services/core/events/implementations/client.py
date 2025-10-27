from app.models.complex import ClientStart, ClientRestart, ClientStop
from app.services.core.events.core.event import ClientEvent
from app.support.notifier.log_creators.message_creator import LogMessageCreator
from app.support.notifier.sender import LogSender


class OnClientStarted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = ClientStart(**self._client_data)
        text = await creator.client_start(model)
        await sender.general(text, True)


class OnClientRestarted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = ClientRestart(**self._client_data)
        text = await creator.client_restart(model)
        await sender.general(text, True)


class OnClientStopped(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = ClientStop(**self._client_data)
        text = await creator.client_stop(model)
        await sender.general(text, True)
