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
Copy-Item .env.example .env
# Add your NVIDIA API key to .env
streamlit run app.py
```

Get an API key from the [NVIDIA API catalog](https://build.nvidia.com/),
then replace the placeholder `NVIDIA_API_KEY` value in `.env`. The app uses
`nvidia/nemotron-3.5-lightning-30b-a3b` by default; set `NVIDIA_MODEL` in `.env`
to override it. Keep `.env` private and never commit your API key.

Upload a CSV file, then apply structured JSON actions or describe chart edits
in natural language. The app displays the editing history and generated
Vega-Lite specification below the chart.

## Tests

Run the unit tests without making API calls:

```powershell
python -m pytest -q
```

The live NVIDIA integration test is opt-in and may use your API quota:

```powershell
$env:RUN_NVIDIA_INTEGRATION_TESTS = "1"
python -m pytest tests\test_agent_live.py -q
Remove-Item Env:RUN_NVIDIA_INTEGRATION_TESTS
```

## Sample data

`data/monthly_sales.csv` is included as a sample dataset.