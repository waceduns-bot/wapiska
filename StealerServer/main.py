import asyncio
import sys
import uvicorn

from app.server import Server
from config import SERVER_PORT, SERVER_IP


if __name__ == "__main__":
    if sys.platform == 'win32':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    uvicorn.run(Server(), host=SERVER_IP, port=SERVER_PORT, log_level="info")

    #СЕРВЕР ДЛЯ СВЯЗИ С APK 