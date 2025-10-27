class DefaultBody:
    @property
    def json(self) -> dict:
        return self.__dict__


class WorkerOut(DefaultBody):
    def __init__(self, telegram_id: int):
        self.telegram_id = telegram_id


class NewWorkerRegistration(WorkerOut):
    def __init__(self, telegram_id: int, team_name: str, name: str, username: str | None):
        super().__init__(telegram_id)
        self.team_name = team_name
        self.name = name
        self.username = username


class WorkerBasicDataUpdating(WorkerOut):
    def __init__(self, telegram_id: int, name: str, username: str | None):
        super().__init__(telegram_id)
        self.name = name
        self.username = username


class WorkerWebViewUrlChanging(WorkerOut):
    def __init__(self, telegram_id: int, web_view_url: str):
        super().__init__(telegram_id)
        self.web_view_url = web_view_url
