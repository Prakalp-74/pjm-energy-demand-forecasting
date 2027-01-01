"""Run with: uvicorn api:app --host 0.0.0.0 --port 8000"""
from fastapi import FastAPI, HTTPException, Query
from forecast_service import predict_historical

app = FastAPI(title="PJME Hourly Demand Forecast", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/forecast")
def forecast(timestamp: str = Query(description="Eligible historical local hour, e.g. 2018-01-05T18:00:00")):
    try:
        return predict_historical(timestamp)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
