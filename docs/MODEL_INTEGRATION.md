# Threat Model Integration

DWIP loads a local Hugging Face `AutoModelForSequenceClassification` and tokenizer through `backend/llm/model_loader.py`. The current model is a multi-label BERT classifier with the labels `human_trafficking`, `money_laundering`, `terrorism`, and `cyber_threat`.

## Current inference behavior

The classifier truncates input to 512 tokens and returns:

- `label`: the label with the highest confidence.
- `confidence`: confidence for that top label, from 0 to 1.
- `risk_score`: a 0 to 100 score used by alerting.
- `scores`: every model label with a 0 to 100 score.

For multi-label models the default activation is sigmoid. For single-label models the default is softmax. Set `THREAT_MODEL_ACTIVATION` to `sigmoid` or `softmax` only when a model needs an explicit override.

## Adding a second model

1. Place a complete Hugging Face model directory outside Git, for example `models/new-threat-model/`. It must contain a model file, `config.json`, tokenizer files, and an `id2label` mapping.
2. Set `HF_THREAT_MODEL_PATH` to the directory. For Docker, mount it read-only and point the variable at its container path.
3. For a binary or mixed-label classifier, set `THREAT_POSITIVE_LABELS` to labels that represent risk. Example: `THREAT_POSITIVE_LABELS=["threat","malicious"]`. DWIP then uses the highest positive-label probability as `risk_score`, rather than treating a `benign` class as risk.
4. Run `backend/tests` and compare model results against a held-out labelled evaluation set before enabling alerts.

Do not overwrite the current model in place. Use a versioned folder and record the model name, training dataset provenance, metrics, threshold, and approval date in the project documentation.
