from aiogram.fsm.state import StatesGroup, State


class Form(StatesGroup):
    change_worker_web_view_url = State()

