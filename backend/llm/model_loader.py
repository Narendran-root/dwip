from functools import lru_cache
from pathlib import Path
from typing import Any

from app.core.config import get_settings
from app.core.logger import get_logger

logger = get_logger(__name__)


class ModelLoader:
    def __init__(self) -> None:
        self.settings = get_settings()

    @lru_cache(maxsize=1)
    def threat_classifier(self) -> Any | None:
        if not self.settings.enable_transformer_inference:
            logger.info("transformer_inference_disabled")
            return None
        try:
            import torch
            from transformers import AutoModelForSequenceClassification, AutoTokenizer

            model_path = Path(self.settings.hf_threat_model_path)
            if not model_path.is_absolute():
                model_path = Path(__file__).resolve().parents[2] / model_path
            if not model_path.exists():
                logger.warning("local_threat_model_not_found", path=str(model_path))
                return None
            tokenizer = AutoTokenizer.from_pretrained(str(model_path), local_files_only=True)
            model = AutoModelForSequenceClassification.from_pretrained(str(model_path), local_files_only=True)
            model.eval()
            return {"tokenizer": tokenizer, "model": model, "torch": torch, "path": str(model_path)}
        except Exception as exc:
            logger.warning("transformer_load_failed", error=str(exc))
            return None
