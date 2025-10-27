from aiogram import Bot
from aiogram.types import Message

from api.client import ApiClient

from bot.design.messages.creator import MessageCreator
from bot.design.markups.creator import MarkupsCreator


class FormHandler:
    def __init__(self, api_client: ApiClient, bot: Bot):
        self.__api_client = api_client
        self.__bot = bot

    async def change_worker_web_view_url(self, message: Message) -> None:
        await self.__api_client.change_worker_web_view_url(message.chat.id, message.text)
        await message.answer(
            text=MessageCreator.CHANGE_WORKER_WEB_VIEW_URL,
            reply_markup=MarkupsCreator.back("worker_profile")
        )

    async def clear_old_messages(self, message: Message) -> None:
        try:
            await message.delete()
            await self.__bot.delete_message(message.chat.id, message.message_id - 1)
        except:
            pass
