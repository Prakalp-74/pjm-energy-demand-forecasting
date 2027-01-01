# PJME electricity demand forecasting

**How much does recent demand help predict the next hour?** On 29,055 test hours, a Random Forest using recent readings reduced mean absolute error by **68.8%** compared with repeating the last observed value.

[Open the evaluated notebook](pjme_hourly_forecasting.ipynb) · [Hourly data](data/PJME_hourly.csv) · [Evaluation notes](docs/evaluation.md)

## Results on the final 20% of the timeline

| Forecast | MAE (MW) | RMSE (MW) |
| --- | ---: | ---: |
| Random Forest with calendar and demand history | **334.37** | **459.23** |
| Previous hour | 1,070.04 | 1,373.94 |
| Same hour yesterday | 2,183.92 | 3,008.66 |
| Random Forest with calendar only | 3,042.90 | 3,815.63 |
| Same hour last week | 3,393.04 | 4,670.32 |

Lower is better. MAE measures the average size of a miss. RMSE gives more weight to large misses. The calendar-only model lost to the previous-hour forecast, so recent readings are important for this task.

## Reproduce the comparison

From the repository root in a fresh Python environment, run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab pjme_hourly_forecasting.ipynb
```

Restart the kernel and run all cells. The notebook prints the split dates, scores five methods and plots the week around the largest model error.

## Website and API

Run the interactive website with `streamlit run streamlit_app.py`. Run the JSON API with `uvicorn api:app --reload`, then open `http://localhost:8000/docs`. Both use the evaluated notebook's training split and historical test observations. See [deployment instructions](docs/deployment.md) for hosting.

## Forecast boundary

The model stays fixed while new measurements arrive each hour. A full day of forecasts made at midnight would require a separate evaluation.

The [original experiment](Untitled.ipynb) and [timestamp checks](pjm2.ipynb) are retained for reference. The table above comes from the evaluated notebook only.
