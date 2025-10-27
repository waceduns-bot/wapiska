from pydantic import BaseModel
from repositories.core.schemas import BuildKey


class WorkerOut(BaseModel):
    telegram_id: int


class TeamOut(BaseModel):
    name: str


class WorkerAdditionalData(WorkerOut):
    team_name: str
    web_view_url: str
    build_keys: list[BuildKey]


class WorkerExistence(WorkerOut):
    exists: bool


class AllTeamNames(BaseModel):
    names: list[str]


class TeamWorkersTelegramId(TeamOut):
    workers_telegram_id: list[int]


class TeamWorkStatus(TeamOut):
    is_work_active: bool

