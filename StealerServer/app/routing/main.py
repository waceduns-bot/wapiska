from app.models.simple import EncryptedModel
from fastapi import APIRouter, Request
from dependencies import Dependencies


router = APIRouter()
response_service = Dependencies.get_response_service()
client_event_service = Dependencies.get_client_event_service()


@router.post("/gettingData")
async def get_data(model: EncryptedModel) -> EncryptedModel:
    return await response_service.get_data(model)


@router.post("/event")
async def handle_event(request: Request, model: EncryptedModel) -> None:
    await client_event_service.handle_event(request, model)
