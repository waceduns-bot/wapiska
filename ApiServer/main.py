import asyncio
import uvicorn

from app.server import Server
from config import SERVER_PORT, SERVER_IP


if __name__ == "__main__":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    uvicorn.run(Server(), host=SERVER_IP, port=SERVER_PORT, log_level="info")

    #API ДЛЯ ПОЛУЧЕНИЯ И ЗАОЛНЕНИЯ ДАННЫХ ДЛЯ БОТА