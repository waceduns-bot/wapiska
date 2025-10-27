from pydantic import BaseModel


class WorkerIn(BaseModel):
    telegram_id: int


class TeamIn(BaseModel):
    name: str


class NewWorkerRegistration(WorkerIn):
    team_name: str
    name: str
    username: str | None


class WorkerBasicDataUpdating(WorkerIn):
    name: str
    username: str | None


class WorkerWebViewUrlChanging(WorkerIn):
    web_view_url: str


class TeamWorkStatusChanging(TeamIn):
    is_work_active: bool
