from pydantic import BaseModel


class BuildKey(BaseModel):
    value: str
    country_name: str
    worker_telegram_id: int

