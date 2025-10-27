from app.routing import main
from fastapi import FastAPI
from typing import Any


class Server(FastAPI):
    def __init__(self, **extra: Any) -> None:
        super().__init__(**extra)
        self.include_router(main.router)
