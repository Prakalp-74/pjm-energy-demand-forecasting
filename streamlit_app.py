"""Historical one-hour demand forecasting demo."""
import pandas as pd
import streamlit as st
from forecast_service import load_service, predict_historical

st.set_page_config(page_title="PJME Demand Forecast", layout="wide")
st.title("PJME electricity demand forecast")
st.caption("One-hour-ahead historical backtest. Each prediction uses measured demand from the preceding hour, day and week.")

@st.cache_resource(show_spinner="Training the evaluated Random Forest...")
def service():
    return load_service()

try:
    _, test = service()
except (OSError, ValueError) as exc:
    st.error(f"Could not load the model or historical data: {exc}")
    st.stop()

date = st.date_input("Test date", value=test.index.max().date(),
                     min_value=test.index.min().date(), max_value=test.index.max().date())
hours = test.index[test.index.date == date]
if len(hours) == 0:
    st.info("No eligible test hours on this date. Select another date.")
    st.stop()
target = st.selectbox("Target hour (PJME local clock)", hours, index=len(hours) - 1,
                      format_func=lambda value: value.strftime("%Y-%m-%d %H:%M"))
result = predict_historical(str(target))
a, b, c = st.columns(3)
a.metric("Forecast", f"{result['predicted_mw']:,.0f} MW")
b.metric("Observed", f"{result['actual_mw']:,.0f} MW")
c.metric("Absolute error", f"{abs(result['predicted_mw'] - result['actual_mw']):,.0f} MW")

window = test.loc[target - pd.Timedelta(days=3):target + pd.Timedelta(days=3)]
st.line_chart(window["actual"].rename("Observed demand (MW)"))
st.write("Historical test period: 2015-04-09 10:00 through 2018-08-03 00:00. "
         "The model was trained on earlier hours only. Test observations are used as lag inputs as each hour arrives.")
st.info("This dataset ends in 2018. For a real future forecast, connect a current demand feed and validate the time zone and missing readings.")
