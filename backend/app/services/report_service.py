from datetime import UTC, datetime


class ReportService:
    async def build_case_summary(self, case_id: str) -> dict:
        return {
            "case_id": case_id,
            "generated_at": datetime.now(tz=UTC).isoformat(),
            "summary": "No report data is available yet.",
        }
