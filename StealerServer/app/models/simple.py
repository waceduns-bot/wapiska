from pydantic import BaseModel


class EncryptedModel(BaseModel):
    data: str


class DecryptedModel(BaseModel):
    type: str
    data: dict
