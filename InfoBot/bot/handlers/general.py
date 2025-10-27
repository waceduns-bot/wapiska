from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from api.client import ApiClient

from bot.design.messages.creator import MessageCreator
from bot.design.markups.creator import MarkupsCreator
from bot.design.form import Form


class GeneralHandler:
    def __init__(self, api_client: ApiClient):
        self.__api_client = api_client

    async def choose_team(self, message: Message, state: FSMContext) -> None:
        data = {"name": message.from_user.full_name, "username": message.from_user.username}
        await state.set_data(data)
        response = await self.__api_client.get_all_team_names()
        await message.answer(
            MessageCreator.TEAM_SELECTION, reply_markup=MarkupsCreator.choose_team(response.names)
        )

    async def register_worker(self, message: Message, state: FSMContext, team_name: str) -> None:
        data = await state.get_data()
        await self.__api_client.register_new_worker(team_name, message.chat.id, data["name"], data["username"])
        await message.edit_text(
            MessageCreator.TEAM_SELECTION_COMPLETED,
            reply_markup=MarkupsCreator.back("worker_profile")
        )
        await state.clear()

    async def worker_profile(self, message: Message, is_called_from_start_command: bool = True) -> None:
        data = await self.__api_client.get_worker_additional_data(message.chat.id)
        text = MessageCreator.worker_profile(data)
        markup = MarkupsCreator().worker_profile
        if is_called_from_start_command:
            await message.answer(text, reply_markup=markup)
        else:
            await message.edit_text(text, reply_markup=markup)

    async def update_worker_info(self, message: Message) -> None:
        await self.__api_client.update_worker_basic_data(
            message.chat.id, message.from_user.full_name, message.from_user.username
        )

    @staticmethod
    async def ask_worker_new_web_view_url(message: Message, state: FSMContext) -> None:
        await message.edit_text(
            MessageCreator.ASK_NEW_WORKER_WEB_VIEW_URL,
            reply_markup=MarkupsCreator.back("worker_profile")
        )
        await state.set_state(Form.change_worker_web_view_url)

    async def back_to_menu(self, message: Message, back_to: str) -> None:
        if back_to == "worker_profile":
            await self.worker_profile(message, False)
