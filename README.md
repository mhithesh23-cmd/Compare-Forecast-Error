# Compare Forecast Errors — Task 3

This project compares three simple forecasting methods on a simulated daily
demand dataset using a chronological 80/20 split.

## Methods
- Naive: previous day's demand.
- Moving Average: average of the previous 7 observations.
- Seasonal Naive: demand from 7 days earlier.

## Run in VS Code / PowerShell

Open a terminal in this project folder, then run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/compare_forecasts.py
```

If PowerShell blocks activation, use:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src/compare_forecasts.py
```

## Deliverables
After running, the `outputs` folder contains:
- `forecast_comparison.csv`
- `validation_metrics.csv`
- `forecast_comparison.png`
- `mae_comparison.png`

## Validation
Compare MAE and RMSE in `validation_metrics.csv`. Smaller values mean lower
average forecast errors. The script prints the best method by MAE.

## Data note
The included dataset is simulated. If your Task 2 assignment supplied a
specific licensed dataset, replace `data/demand_data.csv` with it and retain
the `date` and `demand` column names.
