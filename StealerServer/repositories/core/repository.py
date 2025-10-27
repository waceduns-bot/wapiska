from repositories.core.connector import SqlConnector


class Repository:
    def __init__(self, connector: SqlConnector) -> None:
        self._connector = connector
