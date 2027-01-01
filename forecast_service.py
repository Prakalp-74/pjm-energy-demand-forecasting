"""Shared, reproducible PJME one-hour forecast service."""
from functools import lru_cache
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestRegressor

DATA = Path(__file__).resolve().parent / "data" / "PJME_hourly.csv"
FEATURES = ["hour", "weekday", "month", "lag_1", "lag_24", "lag_168"]


@lru_cache(maxsize=1)
def load_service():
    raw = pd.read_csv(DATA, parse_dates=["Datetime"])
    load = raw.set_index("Datetime")["PJME_MW"].sort_index()
    load = load.loc[~load.index.duplicated(keep=False)].asfreq("h")
    examples = load.to_frame("actual")
    for hours in (1, 24, 168):
        examples[f"lag_{hours}"] = load.shift(hours)
    examples["hour"] = load.index.hour
    examples["weekday"] = load.index.dayofweek
    examples["month"] = load.index.month
    cutoff = load.index[int(len(load) * 0.8)]
    examples = examples.dropna()
    train = examples.loc[examples.index < cutoff]
    test = examples.loc[examples.index >= cutoff]
    model = RandomForestRegressor(
        n_estimators=40, min_samples_leaf=5, max_depth=18,
        random_state=42, n_jobs=2,
    )
    model.fit(train[FEATURES], train["actual"])
    return model, test


def predict_historical(timestamp: str):
    """Predict a held-out hour using observed preceding hours, not future inputs."""
    model, test = load_service()
    try:
        target = pd.Timestamp(timestamp)
    except (TypeError, ValueError) as exc:
        raise ValueError("Use a valid timestamp such as 2018-01-05T18:00:00") from exc
    if target.tzinfo is not None:
        raise ValueError("Use a naive PJME local clock timestamp without an offset")
    if target not in test.index:
        raise ValueError(
            f"Choose an eligible test hour from {test.index.min()} through {test.index.max()}"
        )
    row = test.loc[target]
    prediction = float(model.predict(test.loc[[target], FEATURES])[0])
    return {
        "timestamp": target.isoformat(),
        "predicted_mw": round(prediction, 2),
        "actual_mw": float(row["actual"]),
        "previous_hour_mw": float(row["lag_1"]),
        "previous_day_mw": float(row["lag_24"]),
        "previous_week_mw": float(row["lag_168"]),
        "model": "RandomForestRegressor",
        "forecast_type": "historical one-hour-ahead backtest",
    }
