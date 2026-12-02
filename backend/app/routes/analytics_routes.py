from fastapi import APIRouter

from backend.app.controllers.analytics_controller import get_historical_analytics

router = APIRouter(prefix="/analytics", tags=["historical analytics"])


@router.get("/historical")
def historical_analytics():
    return get_historical_analytics()
