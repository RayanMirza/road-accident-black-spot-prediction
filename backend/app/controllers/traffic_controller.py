"""Live traffic adapter.

TomTom is used when TOMTOM_API_KEY is configured.  The deterministic fallback
keeps the college demonstration usable without exposing an API key, and is
explicitly marked as demo data in every response.
"""
import os
from datetime import datetime, timezone

import requests


def _adjustment(congestion_percent: float) -> int:
    if congestion_percent >= 70:
        return 20
    if congestion_percent >= 45:
        return 12
    if congestion_percent >= 20:
        return 6
    return 0


def _status(congestion_percent: float) -> str:
    if congestion_percent >= 70:
        return "Heavy"
    if congestion_percent >= 45:
        return "Moderate"
    return "Free flow"


def _format(current_speed: float, free_flow_speed: float, source: str):
    congestion = max(0, min(100, round((1 - current_speed / free_flow_speed) * 100))) if free_flow_speed else 0
    return {
        "current_speed_kmh": round(current_speed, 1),
        "free_flow_speed_kmh": round(free_flow_speed, 1),
        "congestion_percent": congestion,
        "status": _status(congestion),
        "risk_adjustment": _adjustment(congestion),
        "source": source,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }


def get_traffic(latitude: float, longitude: float):
    api_key = os.getenv("TOMTOM_API_KEY")
    if api_key:
        try:
            response = requests.get(
                f"https://api.tomtom.com/traffic/services/4/flowSegmentData/absolute/10/json",
                params={"point": f"{latitude},{longitude}", "key": api_key},
                timeout=8,
            )
            response.raise_for_status()
            flow = response.json()["flowSegmentData"]
            return _format(
                float(flow["currentSpeed"]),
                float(flow["freeFlowSpeed"]),
                "TomTom live traffic",
            )
        except (requests.RequestException, KeyError, ValueError):
            # A live provider outage should not make the map unusable.
            pass

    # Deterministic fallback, intentionally never described as real-time data.
    seed = abs(int(latitude * 1000) + int(longitude * 1000))
    free_flow = 42.0
    current = 18.0 + (seed % 20)
    return _format(current, free_flow, "Demo estimate — add TOMTOM_API_KEY for live traffic")
