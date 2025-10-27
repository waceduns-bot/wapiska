from app.models.complex import (
    BalanceReceipt, RetryPayment, SimPaymentConfirmationCodeReceipt, SimPaymentCompletion,
    SimTransferConfirmationCodeReceipt, KoronaPayTransferCompletion
)

from app.services.core.events.core.event import ClientEvent
from app.support.notifier.log_creators.message_creator import LogMessageCreator
from app.support.notifier.sender import LogSender


class OnBalanceReceived(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = BalanceReceipt(**self._client_data)
        text = creator.balance_receipt(model)
        await sender.general(text, True)


class OnTriedPaymentAgain(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = RetryPayment(**self._client_data)
        text = creator.retry_payment(model)
        await sender.general(text, True)


class OnSimPaymentConfirmationCodeReceived(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = SimPaymentConfirmationCodeReceipt(**self._client_data)
        text = creator.sim_payment_confirmation_code_receipt(model)
        await sender.general(text)


class OnSimPaymentCompleted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = SimPaymentCompletion(**self._client_data)
        text = creator.sim_payment_completion(model)
        await sender.profit(text)


class OnSimTransferConfirmationCodeReceived(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = SimTransferConfirmationCodeReceipt(**self._client_data)
        text = creator.sim_transfer_confirmation_code_receipt(model)
        await sender.general(text, True)


class OnKoronaPayTransferCompleted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = KoronaPayTransferCompletion(**self._client_data)
        text = creator.korona_pay_transfer_completion(model)
        await sender.profit(text)
