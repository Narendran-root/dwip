from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.exceptions import ResourceNotFoundError
from app.models.intelligence import IntelligenceStatus
from app.repositories.alert_repository import AlertRepository
from app.repositories.intelligence_repository import IntelligenceRepository
from app.schemas.intelligence import IntelligenceAnalysisRead, IntelligenceCreate, IntelligenceList, IntelligenceRead
from app.services.graph_service import GraphService
from llm.classifier import ThreatClassifier
from llm.parser import classification_to_payload
from nlp.anonymizer import Anonymizer
from nlp.cleaner import TextCleaner
from nlp.entity_extractor import EntityExtractor
from nlp.lang_detect import LanguageDetector


class IntelligenceService:
    def __init__(self, session: AsyncSession) -> None:
        self.repository = IntelligenceRepository(session)
        self.alerts = AlertRepository(session)
        self.settings = get_settings()

    async def analyze_text(self, text: str, *, item_id: str | None = None) -> IntelligenceAnalysisRead:
        cleaned = TextCleaner().clean(text)
        anonymized = Anonymizer().anonymize(cleaned)
        entities = EntityExtractor().extract(anonymized)
        classification = classification_to_payload(ThreatClassifier().classify(anonymized))
        graph = None
        if item_id is not None:
            graph = await GraphService().persist_intelligence_graph(
                item_id=item_id,
                entities=entities,
                classification=classification,
            )
        return IntelligenceAnalysisRead(
            cleaned_text=anonymized,
            language=LanguageDetector().detect(anonymized),
            entities=entities,
            classification=classification,
            graph=graph,
            alert_created=False,
        )

    async def ingest(self, payload: IntelligenceCreate) -> IntelligenceRead:
        item = await self.repository.create(**payload.model_dump())
        analysis = await self.analyze_text(payload.raw_text, item_id=str(item.id))
        item = await self.repository.update(
            item,
            cleaned_text=analysis.cleaned_text,
            language=analysis.language,
            entities=analysis.entities,
            risk_score=analysis.classification["risk_score"],
            status=IntelligenceStatus.PROCESSED,
            threat_metadata={
                **payload.threat_metadata,
                "classification": analysis.classification,
                "graph": analysis.graph,
            },
        )
        if analysis.classification["risk_score"] >= self.settings.threat_alert_threshold:
            await self.alerts.create(
                title=f"{analysis.classification['label']} risk detected",
                description=analysis.cleaned_text[:1000],
                severity="high" if analysis.classification["risk_score"] < 85 else "critical",
                score=analysis.classification["risk_score"],
                context={
                    "intelligence_id": str(item.id),
                    "classification": analysis.classification,
                    "entities": analysis.entities,
                },
            )
        return IntelligenceRead.model_validate(item)

    async def list_items(self, *, limit: int, offset: int) -> IntelligenceList:
        items, total = await self.repository.list(limit=limit, offset=offset)
        return IntelligenceList(
            items=[IntelligenceRead.model_validate(item) for item in items],
            total=total,
            limit=limit,
            offset=offset,
        )

    async def mark_processed(
        self,
        item_id: UUID,
        *,
        cleaned_text: str,
        language: str | None,
        entities: dict,
        risk_score: float,
    ) -> IntelligenceRead:
        item = await self.repository.get(item_id)
        if item is None:
            raise ResourceNotFoundError("Intelligence item was not found.")
        item = await self.repository.update(
            item,
            cleaned_text=cleaned_text,
            language=language,
            entities=entities,
            risk_score=risk_score,
            status=IntelligenceStatus.PROCESSED,
        )
        return IntelligenceRead.model_validate(item)
