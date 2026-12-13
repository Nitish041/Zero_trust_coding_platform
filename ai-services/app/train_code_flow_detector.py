"""Download 2,000 public Python files, train the detector, and save a model.

Only source text is downloaded and parsed with ``ast``; downloaded code is never
imported or executed. Re-run this script to rebuild the dataset and model.
"""
from __future__ import annotations

import io
import json
import random
import ast
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
from sklearn.metrics import precision_recall_fscore_support

from app.services.anomaly_detection.engine import CodeAnomalyDetector

TARGET_SAMPLES = 2_000
RANDOM_SEED = 42
DATA_DIR = Path(__file__).resolve().parent / "data"
MODEL_PATH = Path(__file__).resolve().parent / "models" / "code_flow_detector.pkl"
METRICS_PATH = Path(__file__).resolve().parent / "models" / "code_flow_detector_metrics.json"
# Public repositories used as normal-code sources. Their respective licences
# remain applicable; do not redistribute the downloaded source as this project.
SOURCES = [
    ("django", "django", "main"),
    ("scikit-learn", "scikit-learn", "main"),
    ("pallets", "flask", "main"),
    ("psf", "requests", "main"),
    ("pytest-dev", "pytest", "main"),
]


def download_normal_samples() -> list[str]:
    samples: list[str] = []
    # Leave a small margin because smaller repositories may not contain the
    # requested number of eligible functions.
    per_source_limit = 450
    for owner, repository, branch in SOURCES:
        source_samples: list[str] = []
        url = f"https://codeload.github.com/{owner}/{repository}/zip/refs/heads/{branch}"
        print(f"Downloading {owner}/{repository}...")
        with urllib.request.urlopen(url, timeout=90) as response:
            archive = zipfile.ZipFile(io.BytesIO(response.read()))
        for info in archive.infolist():
            if not info.filename.endswith(".py") or info.file_size < 80 or info.file_size > 100_000:
                continue
            try:
                source = archive.read(info).decode("utf-8")
                tree = ast.parse(source, filename=info.filename)
            except (UnicodeDecodeError, SyntaxError, ValueError):
                continue
            # Train on individual functions instead of whole repositories. This
            # makes the learned distribution useful for the function-level code
            # flows users submit to the API, rather than merely detecting a file
            # that is unusually large.
            for node in ast.walk(tree):
                if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                function_source = ast.get_source_segment(source, node) or ast.unparse(node)
                if 80 <= len(function_source) <= 25_000:
                    source_samples.append(function_source)
            if len(source_samples) >= per_source_limit:
                break
        random.Random(RANDOM_SEED).shuffle(source_samples)
        samples.extend(source_samples[:per_source_limit])
    unique = list(dict.fromkeys(samples))
    if len(unique) < TARGET_SAMPLES:
        raise RuntimeError(f"Only collected {len(unique)} valid examples; need {TARGET_SAMPLES}.")
    random.Random(RANDOM_SEED).shuffle(unique)
    selected = unique[:TARGET_SAMPLES]
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "normal_python_2000.json").write_text(json.dumps(selected), encoding="utf-8")
    return selected


def synthetic_anomalies() -> list[str]:
    """Evaluation-only structural outliers; they are not security labels."""
    nested_branches = (
        "def deeply_nested(value):\n"
        + "".join("    " * (level + 1) + "if value:\n" for level in range(15))
        + "    " * 16 + "return value\n"
    )
    nested_loops = (
        "def deeply_iterative(items):\n"
        + "".join("    " * (level + 1) + "for value in items:\n" for level in range(10))
        + "    " * 11 + "print(value)\n"
        + "    return len(items)\n"
    )
    call_storm = "def call_storm(handler, value):\n" + "".join(
        f"    value = handler(value, {index})\n" for index in range(60)
    ) + "    return value\n"
    return [nested_branches] * 34 + [nested_loops] * 33 + [call_storm] * 33


def main() -> None:
    samples = download_normal_samples()
    split = int(len(samples) * 0.8)
    train, holdout = samples[:split], samples[split:]
    validation_detector = CodeAnomalyDetector(contamination=0.03).fit(train, holdout)
    normal_predictions = [result.is_suspicious for result in map(validation_detector.predict, holdout)]
    anomalies = synthetic_anomalies()
    anomaly_predictions = [result.is_suspicious for result in map(validation_detector.predict, anomalies)]
    truth = np.array([0] * len(holdout) + [1] * len(anomalies))
    predicted = np.array(normal_predictions + anomaly_predictions, dtype=int)
    precision, recall, f1, _ = precision_recall_fscore_support(truth, predicted, average="binary", zero_division=0)
    metrics = {
        "training_samples": TARGET_SAMPLES,
        "holdout_normal_samples": len(holdout),
        "synthetic_anomaly_samples": len(anomalies),
        "false_positive_rate_on_holdout": round(float(np.mean(normal_predictions)), 4),
        "synthetic_anomaly_precision": round(float(precision), 4),
        "synthetic_anomaly_recall": round(float(recall), 4),
        "synthetic_anomaly_f1": round(float(f1), 4),
        "notes": "Anomaly metrics use synthetic structural outliers; they are not a real-world security benchmark.",
    }
    production_detector = CodeAnomalyDetector(contamination=0.03).fit(samples)
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    production_detector.save(str(MODEL_PATH))
    METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))
    print(f"Saved model: {MODEL_PATH}")


if __name__ == "__main__":
    main()
