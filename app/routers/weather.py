from fastapi import APIRouter, Depends

from app.auth import get_current_user
from app.services.weather import current_weather

router = APIRouter()


@router.get("/weather")
def weather(latitude: float, longitude: float, user: str = Depends(get_current_user)) -> dict:
    return current_weather(latitude, longitude)
