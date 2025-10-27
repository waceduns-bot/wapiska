from pydantic import BaseModel


class Client(BaseModel):
    id: int
    build_key_value: str
    build_version: str
    country_name: str


class BuildKey(BaseModel):
    value: str
    country_name: str
    worker_telegram_id: int


class TeamConfig(BaseModel):
    class Channels(BaseModel):
        """Important: Phone numbers are represented by a dictionary, where the key is the name of the country,
        the value is the telegram channels config value."""
        admin: int
        phone_numbers: dict[str, int]
        telephony_archive: int
        sms: int
        push: int

    is_work_active: bool
    notifier_bot_token: str
    retransmitter_phone_number: str
    channels: Channels


class Worker(BaseModel):
    telegram_id: int
    name: str
    username: str | None
    team_name: str
    web_view_url: str
