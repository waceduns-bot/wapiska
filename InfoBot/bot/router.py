import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

from api.client import api_client

from bot.design.form import Form
from bot.handlers.general import GeneralHandler
from bot.handlers.form import FormHandler

from config import BOT_TOKEN, BLACK_LIST


global general_handler
general_handler: GeneralHandler
global form_handler
form_handler: FormHandler

router = Dispatcher(storage=MemoryStorage())


@router.message(Command("start"))
async def start(message: Message, state: FSMContext):
    if message.chat.id in BLACK_LIST:
        return
    if (await api_client.worker_exists(message.chat.id)).exists:
        await general_handler.worker_profile(message)
        await general_handler.update_worker_info(message)
    else:
        await general_handler.choose_team(message, state)


@router.message()
async def handle_messages(message: Message, state: FSMContext):
    current_state = await state.get_state()

    if current_state is not None:
        await form_handler.clear_old_messages(message)
        await state.clear()

    if current_state == Form.change_worker_web_view_url:
        await form_handler.change_worker_web_view_url(message)


@router.callback_query()
async def handler_callbacks(callback_query: CallbackQuery, state: FSMContext):
    message = callback_query.message
    query_type = callback_query.data.split("$")[0]
    query_data = callback_query.data.split("$")[1]

    match query_type:
        case "choose_team":
            await general_handler.register_worker(message, state, query_data)
        case "ask_worker_new_web_view_url":
            await general_handler.ask_worker_new_web_view_url(message, state)
        case "back_to_menu":
            await general_handler.back_to_menu(message, query_data)


async def run():
    bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode='HTML', link_preview_is_disabled=True))

    global form_handler
    form_handler = FormHandler(api_client, bot)
    global general_handler
    general_handler = GeneralHandler(api_client)

    logging.basicConfig(level=logging.INFO)
    await router.start_polling(bot)
