from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.alert import Alert, AlertStatus
from app.models.case import Case, CaseStatus
from app.models.intelligence import IntelligenceItem, IntelligenceStatus
from app.models.threat import Threat, ThreatSeverity
from app.schemas.analytics import DashboardMetrics, ForecastRead


class ForecastingService:
    def __init__(self, session: AsyncSession | None = None) -> None:
        self.session = session

    async def dashboard_metrics(self) -> DashboardMetrics:
        if self.session is None:
            return DashboardMetrics(
                open_alerts=0,
                active_cases=0,
                high_risk_threats=0,
                processed_intelligence=0,
                average_risk_score=0.0,
            )
        open_alerts = await self.session.scalar(select(func.count()).select_from(Alert).where(Alert.status == AlertStatus.OPEN))
        active_cases = await self.session.scalar(select(func.count()).select_from(Case).where(Case.status != CaseStatus.CLOSED))
        high_risk_threats = await self.session.scalar(
            select(func.count()).select_from(Threat).where(Threat.severity.in_([ThreatSeverity.HIGH, ThreatSeverity.CRITICAL]))
        )
        processed_intelligence = await self.session.scalar(
            select(func.count()).select_from(IntelligenceItem).where(IntelligenceItem.status == IntelligenceStatus.PROCESSED)
        )
        average_risk_score = await self.session.scalar(select(func.avg(IntelligenceItem.risk_score)).select_from(IntelligenceItem))
        return DashboardMetrics(
            open_alerts=int(open_alerts or 0),
            active_cases=int(active_cases or 0),
            high_risk_threats=int(high_risk_threats or 0),
            processed_intelligence=int(processed_intelligence or 0),
            average_risk_score=round(float(average_risk_score or 0.0), 2),
        )

    async def forecast_volume(self, horizon_days: int = 7) -> ForecastRead:
        return ForecastRead(
            horizon_days=horizon_days,
            predicted_volume=0.0,
            confidence=0.0,
            drivers=["insufficient historical data"],
        )
