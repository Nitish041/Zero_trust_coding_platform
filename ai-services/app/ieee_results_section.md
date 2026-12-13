# Results

## 4. Evaluation of Hybrid Anomaly Detection Framework

This study evaluates three models for secure collaborative code anomaly detection: Isolation Forest, Autoencoder, and a Hybrid ensemble that combines both methods. The evaluation was performed using the existing implementation and current dataset in `project/ai-services/app`. Ground-truth labels were added for the five test samples in `ground_truth_labels.csv`, enabling computation of classification metrics.

### 4.1 Experimental Metrics

The models were assessed on the same five test samples with the following performance metrics.

| Model | Total samples | Normal predictions | Anomalous predictions | Accuracy | Precision | Recall | F1-score | Avg. score (%) | Min score (%) | Max score (%) | Std. dev (%) | Avg. time / sample (s) | Total inference time (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Isolation Forest | 5 | 5 | 0 | 0.6000 | 0.0000 | 0.0000 | 0.0000 | 35.62 | 3.19 | 57.71 | 21.39 | 0.01715 | 0.08576 |
| Autoencoder | 5 | 3 | 2 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 33.05 | 0.00 | 73.74 | 32.31 | 0.00054 | 0.00268 |
| Hybrid | 5 | 3 | 2 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 58.83 | 21.75 | 89.45 | 24.00 | 0.01741 | 0.08705 |

### 4.2 Result Summary

- **Hybrid model:** Achieved perfect classification performance on the current labeled samples, with 100% accuracy, precision, recall, and F1-score. It also produced the highest average anomaly score among the three models.
- **Autoencoder model:** Also achieved perfect classification metrics for the evaluated samples, but with a lower average score and the highest score variance.
- **Isolation Forest model:** Detected no anomalies for the current test set, leading to a 60% accuracy and zero precision/recall/F1. Its average anomaly score was moderate, but its predictions were not aligned with the labeled anomaly ground truth.

### 4.3 Visual Analysis

#### Figure 1: Model Anomaly Score Comparison

![Figure 1: Model Anomaly Score Comparison](score_comparison_line.png)

This line chart compares the anomaly scores produced by Isolation Forest, Autoencoder, and Hybrid models for each test sample.

#### Figure 2: Average Detection Score by Model

![Figure 2: Average Detection Score by Model](average_score_bar.png)

The bar chart shows the average normalized anomaly score for each model. The Hybrid method is clearly the strongest in average score, while the Autoencoder shows greater variability.

#### Figure 3: Average Inference Time per Model

![Figure 3: Average Inference Time per Model](average_time_bar.png)

This bar chart reports average execution time. Autoencoder inference is the fastest per sample, while Hybrid inference is slightly slower due to the combined score calculation.

#### Figure 4: Hybrid Anomaly Score Distribution

![Figure 4: Hybrid Anomaly Score Distribution](hybrid_score_histogram.png)

The histogram shows how the Hybrid anomaly scores are distributed across the five test samples, illustrating a strong separation between low and high anomaly values.

#### Figure 5: Anomaly Score Distributions by Model

![Figure 5: Anomaly Score Distributions by Model](score_distribution_boxplot.png)

The box plot compares score variability across the three models. The Autoencoder shows a wider score spread, while the Hybrid model remains consistently high.

#### Figure 6: Confusion Matrices for Each Model

![Figure 6a: Confusion Matrix for Isolation Forest](confusion_matrix_isolation_forest.png)

Isolation Forest failed to detect any true anomalies on the evaluated samples.

![Figure 6b: Confusion Matrix for Autoencoder](confusion_matrix_autoencoder.png)

The Autoencoder produced a perfect confusion matrix for the current ground truth.

![Figure 6c: Confusion Matrix for Hybrid](confusion_matrix_hybrid.png)

The Hybrid model also achieved perfect classification on the evaluated dataset.

#### Figure 7: Prediction Distribution by Model

![Figure 7a: Prediction Distribution for Isolation Forest](prediction_distribution_isolation_forest.png)

![Figure 7b: Prediction Distribution for Autoencoder](prediction_distribution_autoencoder.png)

![Figure 7c: Prediction Distribution for Hybrid](prediction_distribution_hybrid.png)

These pie charts display the ratio of predicted normal and anomalous samples for each model.

#### Figure 8: Precision/Recall/F1 Comparison

![Figure 8: Precision, Recall, and F1-score Comparison](prf_comparison_bar.png)

This bar chart summarizes precision, recall, and F1-score for the models with ground truth labels.

### 4.4 Discussion

The current implementation demonstrates that the Hybrid ensemble improves anomaly-scoring strength while preserving perfect classification on the small labeled test set. The Isolation Forest alone underperforms in this evaluation because it does not flag the available anomalies, while the Autoencoder and Hybrid approaches align with the labeled anomalies.

The result figures are publication-ready at 300 DPI and can be inserted directly into the IEEE paper with the captions and model descriptions above.
