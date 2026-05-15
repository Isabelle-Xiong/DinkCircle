from app.models import league
from app.services import league_service
from fastapi import APIRouter

router = APIRouter(prefix="/api/leagues", tags=["leagues"])

@router.get("")
def list_leagues():
    return league_service.get_leagues()

