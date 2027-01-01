# Deploy the PJME forecasting demo

The website and API reproduce the evaluated notebook's one-hour-ahead historical backtest. They train the same forest once per process, using only the first 80% of the hourly timeline. Training may take time on the first request or first page load. The CSV must be present at `data/PJME_hourly.csv`.

## Website: Streamlit Community Cloud

Connect this GitHub repository, choose `streamlit_app.py` as the main file, and deploy. The host installs `requirements.txt`. The app lets visitors select an eligible historical test hour and compare the prediction with its recorded demand. Reboots retrain the model; a host with insufficient memory may require a larger plan or a prebuilt model artifact.

## API: Docker host

Build and run locally:

```bash
docker build -t pjme-forecast .
docker run --rm -p 8000:8000 pjme-forecast
```

Open `http://localhost:8000/docs` for interactive API docs. Check `http://localhost:8000/health`; then try:

```text
http://localhost:8000/forecast?timestamp=2018-01-05T18:00:00
```

On a container host, connect the repository, select Dockerfile deployment and expose the service port. Allocate enough memory for pandas, the dataset and the forest. The first forecast request trains the model and may time out on a small host. Add a generated artifact after verifying a reproducible training job if cold starts become a problem.

The API accepts only eligible historical hours. The source CSV ends in 2018; neither interface claims a live forecast. A production forecasting service needs a current hourly demand feed, stable time-zone handling, scheduled ingestion, retraining and monitoring.
