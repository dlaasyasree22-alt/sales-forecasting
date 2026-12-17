# Sales Forecasting

Analysis and forecasting of Superstore sales from 2015 to 2018 (9,800 records), with anomaly detection, product segmentation and a Streamlit dashboard.

## What I Did

- Explored sales by category, region and month
- Split the monthly sales into trend and seasonality
- Compared three forecasting models
- Found unusual sales weeks using Z-score and Isolation Forest
- Grouped product sub-categories using K-Means

## Forecasting Results

Trained on the first 36 months and tested on the last 12.

| Model | MAE | RMSE |
|-------|-----|------|
| Holt-Winters | 10,545 | **12,062** |
| Prophet | **9,840** | 14,133 |
| XGBoost | 15,444 | 18,932 |

Holt-Winters has the lowest RMSE and Prophet has the lowest MAE.

## Key Findings

- Technology earned the most revenue, about $827,000
- East had the most consistent yearly growth
- November had the highest total sales across the four years

![Monthly sales](charts/chart1.png)

More charts are in the `charts/` folder, and a short business report is in `summary.docx`.

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

For the full analysis, open `analysis.ipynb` in Jupyter Notebook and run all cells.
