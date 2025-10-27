import os

from app.models.complex import SmsArchiveInterception


class LogFileCreator:
    @staticmethod
    def create_sms_archive_interception_file(model: SmsArchiveInterception) -> str:
        path = f"app/support/notifier/log_creators/temp_data/{model.clientId}.txt"
        archive = ""
        i = 1
        for sms in model.archive:
            archive += f"{i}) Тип: {sms.type}. Номер: {sms.phoneNumber}.\n   Текст: {sms.text}.\n\n"
            i += 1
        with open(path, "w", encoding="UTF-8") as f:
            f.write(archive)
        return path

    @staticmethod
    def try_delete(path: str) -> bool:
        try:
            os.remove(path)
            return True
        except Exception as e:
            print(f"Ошибка при удалении {path}: {type(e)}.")
            return False
