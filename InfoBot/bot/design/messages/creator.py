from api.schemas.incoming import WorkerAdditionalData
from bot.design.messages.utils import get_pattern, add_flag_to_country


class MessageCreator:
    TEAM_SELECTION = "<b>👋Добро пожаловать! Пожалуйста, выберите свою тиму</b>:"
    TEAM_SELECTION_COMPLETED = "<b>✅Благодарим за выбор. Вернитесь в главное меню:</b>"
    ASK_NEW_WORKER_WEB_VIEW_URL = "<b>Пожалуйста, отправьте новую ссылку для ВебВью:</b>"
    CHANGE_WORKER_WEB_VIEW_URL = "<b>✅Новая ссылка была успешно отправлена на сервер!</b>"

    @staticmethod
    def worker_profile(model: WorkerAdditionalData) -> str:
        pattern = get_pattern("worker_profile")
        text = ""
        for build_key in model.build_keys:
            country = add_flag_to_country(build_key.country_name)
            text += f"<b>{country}</b>: <code>{build_key.value}</code>\n"
        return pattern.format(
            team_name=model.team_name, web_view_url=model.web_view_url, build_keys=text
        )
