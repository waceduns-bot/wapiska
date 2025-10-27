from app.support.routing import get_all_routers
from fastapi import FastAPI
from typing import Any


class Server(FastAPI):
    def __init__(self, **extra: Any):
        super().__init__(**extra)
        self.include_router(get_all_routers())
