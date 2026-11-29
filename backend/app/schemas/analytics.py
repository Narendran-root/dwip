from pydantic import BaseModel


class DashboardMetrics(BaseModel):
    open_alerts: int
    active_cases: int
    high_risk_threats: int
    processed_intelligence: int
    average_risk_score: float


class ForecastRead(BaseModel):
    horizon_days: int
    predicted_volume: float
    confidence: float
    drivers: list[str]
