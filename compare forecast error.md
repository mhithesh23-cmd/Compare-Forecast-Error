# Task 3: Compare Forecast Errors

## 1. Project Objective
The objective is to compare different forecasting methods using simulated daily demand data and identify which method produces the lowest forecast error.

## 2. Forecasting Methods
Three methods were evaluated:
- Naive Forecast
- 7-Day Moving Average
- 7-Day Seasonal Naive

## 3. Validation Approach
- Total observations: 358
- Training observations: 286
- Validation observations: 72
- Data was split chronologically using an 80/20 split.

## 4. Validation Results

| Method | MAE | RMSE |
|---|---:|---:|
| Seasonal Naive (7-day) | 4.097 | 4.935 |
| Moving Average (7-day) | 4.334 | 5.349 |
| Naive | 5.230 | 6.740 |

The Seasonal Naive method performed best because it achieved the lowest MAE and RMSE.

## 5. Decisions and Assumptions
- Used simulated daily demand data.
- Used the same validation period for all methods.
- Used MAE and RMSE to compare forecast errors.
- Lower error values indicate better forecasting performance.

## 6. Limitations
- The dataset is simulated and does not represent actual business demand.
- Holidays, promotions, and unexpected demand changes are not modeled.
- Results may differ when tested with real-world data.

## 7. Deliverables
- Forecast comparison CSV
- Validation metrics CSV
- Forecast comparison graph
- MAE comparison graph
- Python implementation
- Assumptions documentation

## 8. Conclusion
The Seasonal Naive (7-day) method achieved the lowest forecast errors among the three methods on this validation dataset.
