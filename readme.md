# CSC 290 Visualization Agent

A research prototype for exploring CSV data and authoring interactive charts
with Streamlit and Altair.

## Requirements

- Python 3.10 or newer

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Upload a CSV file, then apply structured JSON actions to edit the chart's axes,
chart type, title, or color. The app displays the editing history and generated
Vega-Lite specification below the chart.

## Sample data

`data/monthly_sales.csv` is included as a sample dataset.