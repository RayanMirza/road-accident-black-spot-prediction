from fastapi import APIRouter, Query

from backend.app.controllers.traffic_controller import get_traffic

router = APIRouter(prefix="/traffic", tags=["traffic"])


@router.get("/flow")
def traffic_flow(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
):
    return get_traffic(latitude, longitude)
