from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.types import FSInputFile

from repositories.core.models import TeamConfig


class LogSender:
    _BOT_PROPERTIES = DefaultBotProperties(parse_mode='HTML', link_preview_is_disabled=True)

    def __init__(self, config: TeamConfig, worker_telegram_id: int) -> None:
        self.__config = config
        self.__channels = config.channels
        self.__worker_telegram_id = worker_telegram_id

    async def general(self, text: str, for_worker: bool = False) -> None:
        chats = [self.__channels.admin]
        if for_worker:
            chats.append(self.__worker_telegram_id)
        await self.__send_to_multiply_users(chats, text)

    async def profit(self, text: str) -> None:
        chats = [self.__channels.admin, self.__worker_telegram_id]
        await self.__send_to_multiply_users(chats, text)

    async def phone_number_interception(self, text: str, country_name: str) -> None:
        await self.__send_to_multiply_users(self.__channels.phone_numbers[country_name], text)

    async def telephony_archive_interception(self, text: str, file_path: str) -> None:
        await self.__send_to_multiply_users(self.__channels.telephony_archive, text, file_path)

    async def sms_interception(self, text: str) -> None:
        await self.__send_to_multiply_users(self.__channels.sms, text)

    async def push_interception(self, text: str) -> None:
        await self.__send_to_multiply_users(self.__channels.push, text)

    async def __send_to_multiply_users(self, chats_id: list | int, text: str, file_path: str = None) -> None:
        if not self.__config.is_work_active:
            return
        if isinstance(chats_id, int):
            chats_id = [chats_id]

        bot = Bot(self.__config.notifier_bot_token, default=self._BOT_PROPERTIES)
        for chat_id in chats_id:
            try:
                if file_path is None:
                    await bot.send_message(chat_id, text)
                else:
                    await bot.send_document(chat_id, FSInputFile(file_path), caption=text)
            except:
                pass
        await bot.session.close()
