from pydantic import BaseModel


class WorkerIn(BaseModel):
    telegram_id: int


class BuildKey(BaseModel):
    value: str
    country_name: str
    worker_telegram_id: int


class WorkerAdditionalData(WorkerIn):
    team_name: str
    web_view_url: str
    build_keys: list[BuildKey]


class WorkerExistence(WorkerIn):
    exists: bool


class AllTeamNames(BaseModel):
    names: list[str]
