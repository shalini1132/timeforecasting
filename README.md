# LSTM Energy Forecasting & SHAP Explainability

This project demonstrates multivariate time series forecasting using an LSTM model, with feature importance interpretation via SHAP. It is designed to benchmark deep learning against classical baselines like Naive, ARIMA, and Exponential Smoothing.

##  Project Structure

- `LSTM_SHAP_Forecasting.ipynb` — Colab notebook with all code for data preprocessing, LSTM training, prediction, metrics, and SHAP analysis.
- `run.py` — Standalone script for data load, LSTM training and prediction.
- `model_evaluation_report.md` — Key metrics, model comparisons, and evaluation plots.
- `Feature_Importance_Summary.md` — SHAP results and feature impact interpretation.
- `actual_vs_predicted.png` — Test set prediction plot.
- `shap_summary_plot.png` — Global feature importance image.
- `shap_force_plot.png` — Local feature explanation (single prediction) image.
- `time_series_dataset.csv` — Multivariate time series dataset.

##  Usage

1. Open, inspect, or execute `LSTM_SHAP_Forecasting.ipynb` in Google Colab (recommended for full provenance and SHAP visuals).
2. Alternatively, run `python run.py` to reproduce model training, prediction, and evaluation metrics.
3. Review results and plots included in the markdown reports.

##  Model Comparison

| Model                 | RMSE   | MAE    | LSTM Improvement |
|-----------------------|--------|--------|------------------|
| Naive (t-1)           | 7.939  | 6.481  | +54.7%           |
| ARIMA (1,1,1)         | 5.418  | 4.337  | +33.6%           |
| Exp Smoothing         | 5.446  | 4.403  | +33.9%           |
| LSTM (Our Model)      | 3.598  | 2.958  | Baseline         |

##  Main Results

| Metric | Value    |
|--------|----------|
| RMSE   | 3.598    |
| MAE    | 2.958    |
| MAPE   | 46.62%   |

## Explainability

- SHAP summary plot ranks time-based (lag) and weather features.
- SHAP force plot explains individual predictions.

##  Author
    K.SHALINI

