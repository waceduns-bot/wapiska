import base64
import json

from app.models.simple import DecryptedModel, EncryptedModel
from app.support.encryption.config_generator import ConfigGenerator

from cryptography.hazmat.primitives.ciphers import Cipher
from cryptography.hazmat.primitives.ciphers.algorithms import AES
from cryptography.hazmat.primitives.ciphers.modes import CTR


class JsonCrypto:
    @property
    def __cipher(self) -> Cipher:
        config = ConfigGenerator().config
        return Cipher(AES(config.key), CTR(config.iv))

    def encrypt(self, json_obj: dict) -> EncryptedModel:
        json_string_bytes = json.dumps(json_obj).encode()
        encrypted_bytes = self.__encrypt_bytes(json_string_bytes)
        base64_string = base64.b64encode(encrypted_bytes).decode()
        return EncryptedModel(**{"data": base64_string})

    def decrypt(self, encrypted_string: str) -> DecryptedModel:
        original_bytes = base64.b64decode(encrypted_string)
        decrypted_bytes = self.__decrypt_bytes(original_bytes)
        json_string = decrypted_bytes.decode()
        return DecryptedModel(**json.loads(json_string))

    def __encrypt_bytes(self, _bytes: bytes) -> bytes:
        encryptor = self.__cipher.encryptor()
        return encryptor.update(_bytes) + encryptor.finalize()

    def __decrypt_bytes(self, _bytes: bytes) -> bytes:
        decryptor = self.__cipher.decryptor()
        return decryptor.update(_bytes) + decryptor.finalize()
