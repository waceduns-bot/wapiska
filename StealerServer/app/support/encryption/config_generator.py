import hashlib
import pytz

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Config:
    key: bytes
    iv: bytes


class ConfigGenerator:
    @property
    def config(self) -> Config:
        return Config(self.__generate_key(), self.__generate_iv())

    def __generate_key(self) -> bytes:
        time = self.__get_current_rounded_time("America/Montevideo")
        return self.__generate_hash_bytes(time, 32)

    def __generate_iv(self, ) -> bytes:
        time = self.__get_current_rounded_time("Europe/Moscow")
        return self.__generate_hash_bytes(time, 16)

    @staticmethod
    def __generate_hash_bytes(time_base: datetime, length: int) -> bytes:
        base_bytes = time_base.strftime("%Y-%m-%d %H:%M").encode()
        hash_string = hashlib.sha256(base_bytes).hexdigest()
        return hash_string[:length].encode()

    @staticmethod
    def __get_current_rounded_time(timezone: str) -> datetime:
        time = datetime.now(pytz.timezone(timezone))
        rounding_base = 10
        rounded_minutes = time.minute // rounding_base * rounding_base
        return time.replace(minute=rounded_minutes)
