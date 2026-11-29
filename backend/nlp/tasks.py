from tasks.celery_app import celery_app


@celery_app.task(name="nlp.process_text")
def process_text(text: str) -> dict:
    from llm.classifier import ThreatClassifier
    from nlp.anonymizer import Anonymizer
    from nlp.cleaner import TextCleaner
    from nlp.entity_extractor import EntityExtractor
    from nlp.lang_detect import LanguageDetector

    cleaned = TextCleaner().clean(text)
    anonymized = Anonymizer().anonymize(cleaned)
    classification = ThreatClassifier().classify(anonymized)
    return {
        "cleaned_text": anonymized,
        "language": LanguageDetector().detect(anonymized),
        "entities": EntityExtractor().extract(anonymized),
        "classification": classification.__dict__,
    }
