from app.support.schemas.incoming import TeamWorkStatusChanging
from app.support.schemas.outgoing import AllTeamNames, TeamWorkersTelegramId, TeamWorkStatus

from repositories.implementations import TeamRepository


class TeamService:
    def __init__(self, repository: TeamRepository) -> None:
        self.__repository = repository

    async def get_all_team_names(self) -> AllTeamNames:
        data = {"names": await self.__repository.all_names}
        return AllTeamNames(**data)

    async def get_workers_telegram_id(self, team_name: str) -> TeamWorkersTelegramId:
        return await self.__repository.get_workers_telegram_id(team_name)

    async def get_work_status(self, team_name: str) -> TeamWorkStatus:
        return await self.__repository.get_work_status(team_name)

    async def set_work_status(self, model: TeamWorkStatusChanging) -> None:
        await self.__repository.set_work_status(model)
