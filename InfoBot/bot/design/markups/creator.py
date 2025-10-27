from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types.inline_keyboard_markup import InlineKeyboardMarkup


class MarkupsCreator:
    @property
    def worker_profile(self) -> InlineKeyboardMarkup:
        builder = InlineKeyboardBuilder()
        builder.button(text="Сменить ВебВью🔄", callback_data="ask_worker_new_web_view_url$")
        return builder.as_markup()

    @staticmethod
    def choose_team(team_names: list[str]) -> InlineKeyboardMarkup:
        builder = InlineKeyboardBuilder()
        for name in team_names:
            builder.button(text=name, callback_data=f"choose_team${name}")
        builder.adjust(2)
        return builder.as_markup()

    @staticmethod
    def back(back_to: str) -> InlineKeyboardMarkup:
        builder = InlineKeyboardBuilder()
        builder.button(text="Назад↩️", callback_data=f"back_to_menu${back_to}")
        return builder.as_markup()
