from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[3] / "data" / "bangalore_accidents.csv"


def _counts(frame: pd.DataFrame, column: str, *, ordered=None, limit=None):
    values = frame[column].dropna().astype(str).value_counts()
    if ordered is not None:
        return [
            {"label": str(value), "count": int(values.get(str(value), 0))}
            for value in ordered
        ]
    if limit is not None:
        values = values.head(limit)
    return [{"label": str(label), "count": int(count)} for label, count in values.items()]


def get_historical_analytics():
    """Aggregate the project's historical accident records for dashboard charts."""
    data = pd.read_csv(DATA_PATH)
    hours = pd.to_numeric(data["hour"], errors="coerce").dropna().astype(int)
    hour_counts = hours.value_counts().reindex(range(24), fill_value=0)
    return {
        "total_historical_accidents": int(len(data)),
        "hourly": [{"label": f"{hour:02d}:00", "count": int(hour_counts[hour])} for hour in range(24)],
        "severity": _counts(data, "accident_severity"),
        "weather": _counts(data, "weather", limit=6),
        "source": "Historical Bengaluru accident records",
    }
