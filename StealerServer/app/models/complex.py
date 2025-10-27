from pydantic import BaseModel


class MandatoryClientInfo(BaseModel):
    clientId: int
    buildKeyValue: str
    buildKeyCountry: str
    buildVersion: str


class DefaultClientInfo(MandatoryClientInfo):
    simSlotIndex: int


class LifecycleEvent(MandatoryClientInfo):
    ip: str
    appName: str
    deviceName: str
    deviceSdk: int


class ClientStart(LifecycleEvent):
    simCardCount: int
    devicePhoneNumbers: list[str]
    clipboardText: str
    installedAppNames: list[str]


class ClientRestart(LifecycleEvent):
    simCardCount: int
    devicePhoneNumbers: list[str]
    installedAppNames: list[str]


class ClientStop(LifecycleEvent):
    pass


class PhoneNumberInterception(BaseModel):
    clientId: int
    countryName: str
    phoneNumber: str


class SmsArchiveInterception(MandatoryClientInfo):
    class ArchiveSms(BaseModel):
        type: str
        phoneNumber: str
        text: str

    archive: list[ArchiveSms]


class DcWalletPinCodeFinding(MandatoryClientInfo):
    pinCode: str


class SmsInterception(DefaultClientInfo):
    sender: str
    text: str


class UnsuccessfulSendingSms(DefaultClientInfo):
    recipient: str
    text: str


class PushInterception(MandatoryClientInfo):
    packageName: str
    title: str
    text: str


class BalanceReceipt(DefaultClientInfo):
    success: bool
    amount: int
    cardCount: int
    details: str
    error: str


class RetryPayment(DefaultClientInfo):
    requisites: str
    amount: int


class ExecutionTelephonyRatCommand(DefaultClientInfo):
    success: bool
    commandText: str


class SimPaymentConfirmationCodeReceipt(DefaultClientInfo):
    code: str
    smsText: str


class SimPaymentCompletion(DefaultClientInfo):
    simOperator: str
    amount: int


class SimTransferConfirmationCodeReceipt(DefaultClientInfo):
    operatorPhoneNumber: str
    code: str
    smsText: str


class KoronaPayTransferCompletion(DefaultClientInfo):
    amount: int
