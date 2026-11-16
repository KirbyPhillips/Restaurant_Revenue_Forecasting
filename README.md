# Döner Restaurant Revenue Forecasting

A portfolio prototype using synthetic data for a fictional Dutch döner takeaway.

## Current stage
Stage 1: synthetic dataset created. No real restaurant data is included.

## Dataset
- Daily records from 2024-01-08 to 2026-10-31 after lag-feature preparation
- Target: `daily_revenue`
- Supporting fields: `orders`, `average_order_value`
- Inputs: weekday, month, weekend, public holiday, weather, promotions, opening hours
- Historical features: previous day's revenue, previous week's same-day revenue, trailing 7-day average

All values are fictional. The holiday calendar is simplified for demonstration and must be checked before real deployment.

## Run
```bash
pip install -r requirements.txt
python generate_data.py
```

A model trained on synthetic data will not produce reliable forecasts for a real restaurant. Real deployment requires historical POS data, validation, time-based evaluation, and retraining.

## Limitations

- Training data is synthetic and does not represent actual restaurant sales.
- Promotional and weather relationships are artificially generated.
- Model performance has not been validated against real restaurant sales.
- The forecast currently covers one day ahead.
- The model requires recent historical sales to calculate lag features.
- Revenue forecasting does not directly predict individual product or ingredient demand.