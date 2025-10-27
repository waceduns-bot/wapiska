from app.models.complex import ClientStart, PhoneNumberInterception
from app.models.simple import DecryptedModel

from app.services.core.context_extraction.factory import ClientContextExtractionStrategyFactory
from app.services.core.events.core.event import ClientEvent
from app.services.core.events.core.types import EventTypes
from app.services.core.events.implementations import bank, client, info

from fastapi.requests import Request
from repositories.implementations.all import AllRepositories


class ClientEventFactory:
    def __init__(self, repositories: AllRepositories) -> None:
        self.__repositories = repositories

    async def create_event(self, request: Request, model: DecryptedModel) -> ClientEvent:
        factory = ClientContextExtractionStrategyFactory(self.__repositories)
        extraction_strategy = factory.create_strategy(model.type)

        match model.type:
            case EventTypes.ON_CLIENT_STARTED:
                self.__add_ip_to_data(model, request)
                await self.__repositories.clients.save_client(ClientStart(**model.data))
                return client.OnClientStarted(extraction_strategy, model.data)

            case EventTypes.ON_CLIENT_RESTARTED:
                self.__add_ip_to_data(model, request)
                return client.OnClientRestarted(extraction_strategy, model.data)

            case EventTypes.ON_CLIENT_STOPPED:
                self.__add_ip_to_data(model, request)
                return client.OnClientStopped(extraction_strategy, model.data)

            case EventTypes.ON_PHONE_NUMBER_INTERCEPTED:
                await self.__repositories.clients.set_phone_for_client(PhoneNumberInterception(**model.data))
                return info.OnPhoneNumberIntercepted(extraction_strategy, model.data)

            case EventTypes.ON_SMS_ARCHIVE_INTERCEPTED:
                return info.OnSmsArchiveIntercepted(extraction_strategy, model.data)

            case EventTypes.ON_DC_WALLET_PIN_CODE_FOUND:
                return info.OnDcWalletPinCodeFound(extraction_strategy, model.data)

            case EventTypes.ON_SMS_INTERCEPTED:
                return info.OnSmsIntercepted(extraction_strategy, model.data)

            case EventTypes.ON_SMS_WAS_SENT_UNSUCCESSFULLY:
                return info.OnSmsWasSentUnsuccessfully(extraction_strategy, model.data)

            case EventTypes.ON_PUSH_INTERCEPTED:
                return info.OnPushIntercepted(extraction_strategy, model.data)

            case EventTypes.ON_TELEPHONY_RAT_COMMAND_EXECUTED:
                return info.OnTelephonyRatCommandExecuted(extraction_strategy, model.data)

            case EventTypes.ON_BALANCE_RECEIVED:
                return bank.OnBalanceReceived(extraction_strategy, model.data)

            case EventTypes.ON_TRIED_PAYMENT_AGAIN:
                return bank.OnTriedPaymentAgain(extraction_strategy, model.data)

            case EventTypes.ON_SIM_PAYMENT_CONFIRMATION_CODE_RECEIVED:
                return bank.OnSimPaymentConfirmationCodeReceived(extraction_strategy, model.data)

            case EventTypes.ON_SIM_PAYMENT_COMPLETED:
                return bank.OnSimPaymentCompleted(extraction_strategy, model.data)

            case EventTypes.ON_SIM_TRANSFER_CONFIRMATION_CODE_RECEIVED:
                return bank.OnSimTransferConfirmationCodeReceived(extraction_strategy, model.data)

            case EventTypes.ON_KORONA_PAY_TRANSFER_COMPLETED:
                return bank.OnKoronaPayTransferCompleted(extraction_strategy, model.data)

            case _:
                self.__unknown_event_type(model)

    @staticmethod
    def __add_ip_to_data(model: DecryptedModel, request: Request):
        model.data["ip"] = request.client.host

    @staticmethod
    def __unknown_event_type(model: DecryptedModel) -> None:
        raise TypeError(f"Unknown event type: {model.type}, {model.data}")
