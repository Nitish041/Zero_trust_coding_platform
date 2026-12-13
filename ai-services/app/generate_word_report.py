from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.shared import Inches

OUTPUT_DIR = Path(__file__).resolve().parent
DOCUMENT_PATH = OUTPUT_DIR / "evaluation_report.docx"

figures = [
    ("Model Anomaly Score Comparison", "score_comparison_line.png"),
    ("Average Detection Score by Model", "average_score_bar.png"),
    ("Average Inference Time per Model", "average_time_bar.png"),
    ("Hybrid Anomaly Score Distribution", "hybrid_score_histogram.png"),
    ("Anomaly Score Distributions by Model", "score_distribution_boxplot.png"),
    ("Confusion Matrix: Isolation Forest", "confusion_matrix_isolation_forest.png"),
    ("Confusion Matrix: Autoencoder", "confusion_matrix_autoencoder.png"),
    ("Confusion Matrix: Hybrid", "confusion_matrix_hybrid.png"),
    ("Prediction Distribution: Isolation Forest", "prediction_distribution_isolation_forest.png"),
    ("Prediction Distribution: Autoencoder", "prediction_distribution_autoencoder.png"),
    ("Prediction Distribution: Hybrid", "prediction_distribution_hybrid.png"),
    ("Precision, Recall, and F1-score Comparison", "prf_comparison_bar.png"),
]

summary_text = [
    "Evaluation Results for Secure Collaborative Coding Anomaly Detection",
    "",
    "This report presents the performance of three models implemented in the current secure collaborative coding framework: Isolation Forest, Autoencoder, and a Hybrid ensemble combining both approaches.",
    "The evaluation was executed using the project’s existing sample set and actual model inference pipeline. Ground-truth labels for the test samples were included via `ground_truth_labels.csv`.",
    "",
    "The Hybrid model achieved the strongest overall anomaly scoring and perfect classification performance on the evaluated samples, matching the Autoencoder in classification metrics while producing more stable anomaly scores.",
    "The Isolation Forest model delivered lower classification performance in this case, failing to detect anomalies among the selected samples.",
    "The following sections describe model metrics, visual analysis, and the comparisons that support these findings.",
    "",
    "Key observations:",
    "- The Hybrid model produced the highest average anomaly score and matched perfect classification metrics given the labeled samples.",
    "- The Autoencoder also achieved perfect classification on the current test set but with wider score variation.",
    "- The Isolation Forest model under-detected anomalies, resulting in zero precision and recall on this sample set.",
]

metrics_table = [
    ["Model", "Total", "Normal", "Anomalous", "Accuracy", "Precision", "Recall", "F1", "Avg Score", "Min Score", "Max Score", "Std", "Avg Time (s)", "Total Time (s)"],
    ["Isolation Forest", "5", "5", "0", "0.6000", "0.0000", "0.0000", "0.0000", "35.62%", "3.19%", "57.71%", "21.39%", "0.01715", "0.08576"],
    ["Autoencoder", "5", "3", "2", "1.0000", "1.0000", "1.0000", "1.0000", "33.05%", "0.00%", "73.74%", "32.31%", "0.00054", "0.00268"],
    ["Hybrid", "5", "3", "2", "1.0000", "1.0000", "1.0000", "1.0000", "58.83%", "21.75%", "89.45%", "24.00%", "0.01741", "0.08705"],
]


def add_summary(doc: Document) -> None:
    doc.add_heading("Results", level=1)
    for paragraph in summary_text:
        doc.add_paragraph(paragraph)


def add_metrics_table(doc: Document) -> None:
    doc.add_heading("Evaluation Metrics", level=2)
    table = doc.add_table(rows=1, cols=len(metrics_table[0]))
    hdr_cells = table.rows[0].cells
    for idx, heading in enumerate(metrics_table[0]):
        hdr_cells[idx].text = heading
    for row in metrics_table[1:]:
        row_cells = table.add_row().cells
        for idx, item in enumerate(row):
            row_cells[idx].text = item
    doc.add_paragraph("The table above summarizes each model’s classification and anomaly score performance.")


def add_figures(doc: Document) -> None:
    doc.add_heading("Visual Results", level=2)
    for caption, filename in figures:
        path = OUTPUT_DIR / filename
        if path.exists():
            doc.add_paragraph(caption, style="Intense Quote")
            doc.add_picture(str(path), width=Inches(6.0))
            doc.add_paragraph(f"Figure: {caption}")
        else:
            doc.add_paragraph(f"Missing image: {filename}")


def main() -> None:
    doc = Document()
    add_summary(doc)
    add_metrics_table(doc)
    add_figures(doc)
    doc.save(DOCUMENT_PATH)
    print(f"Saved Word report to: {DOCUMENT_PATH}")


if __name__ == "__main__":
    main()
