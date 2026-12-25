from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "demand_data.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH, parse_dates=["date"]).sort_values("date")
if not {"date", "demand"}.issubset(df.columns):
    raise ValueError("CSV must contain date and demand columns.")
if df["demand"].isna().any():
    raise ValueError("Demand column contains missing values.")
if len(df) < 20:
    raise ValueError("Please provide at least 20 daily observations.")

split = int(len(df) * 0.8)
train = df.iloc[:split].copy()
valid = df.iloc[split:].copy()
all_demand = df["demand"].to_numpy()
valid_positions = np.arange(split, len(df))

# All forecasts use only observations available before or at the forecast origin.
naive = [all_demand[i - 1] for i in valid_positions]
moving_average = [
    np.mean(all_demand[max(0, i - 7):i]) for i in valid_positions
]
seasonal_naive = [
    all_demand[i - 7] if i >= 7 else all_demand[i - 1]
    for i in valid_positions
]

forecast_frame = pd.DataFrame({
    "date": valid["date"].dt.strftime("%Y-%m-%d").to_numpy(),
    "actual_demand": valid["demand"].to_numpy(),
    "naive_forecast": naive,
    "moving_average_7_day": moving_average,
    "seasonal_naive_7_day": seasonal_naive,
})
forecast_frame.to_csv(OUT / "forecast_comparison.csv", index=False)

methods = {
    "Naive": np.array(naive),
    "Moving Average (7-day)": np.array(moving_average),
    "Seasonal Naive (7-day)": np.array(seasonal_naive),
}
actual = valid["demand"].to_numpy()
results = []
for name, prediction in methods.items():
    results.append({
        "method": name,
        "MAE": mean_absolute_error(actual, prediction),
        "RMSE": mean_squared_error(actual, prediction) ** 0.5,
    })

metrics = pd.DataFrame(results).sort_values("MAE")
metrics.to_csv(OUT / "validation_metrics.csv", index=False)
best = metrics.iloc[0]["method"]

plt.figure(figsize=(12, 6))
plt.plot(valid["date"], actual, label="Actual", linewidth=2)
for name, prediction in methods.items():
    plt.plot(valid["date"], prediction, label=name, alpha=0.85)
plt.title("Forecast Error Comparison — Validation Period")
plt.xlabel("Date")
plt.ylabel("Demand")
plt.legend()
plt.tight_layout()
plt.savefig(OUT / "forecast_comparison.png", dpi=150)
plt.close()

plt.figure(figsize=(9, 5))
plt.bar(metrics["method"], metrics["MAE"])
plt.title("MAE Comparison (lower is better)")
plt.ylabel("Mean Absolute Error")
plt.xticks(rotation=12, ha="right")
plt.tight_layout()
plt.savefig(OUT / "mae_comparison.png", dpi=150)
plt.close()

print(f"Rows: {len(df)} | Training: {len(train)} | Validation: {len(valid)}")
print("\nValidation metrics (lower is better):")
print(metrics.to_string(index=False, formatters={"MAE": "{:.3f}".format, "RMSE": "{:.3f}".format}))
print(f"\nBest method by MAE: {best}")
print(f"Outputs saved in: {OUT}")
