# Import Libraries
import streamlit as st
import pandas as pd
import joblib

# --------------------------------
# 1. Page configuration
# --------------------------------

st.set_page_config(
    page_title="Restaurant Revenue Forecast",
    page_icon="🌯",
    layout="centered"
)

# --------------------------------
# 2. Load trained model and data
# --------------------------------

@st.cache_resource
def load_model():
    return joblib.load("models/doner_revenue_model.pkl")

load_model.clear()


@st.cache_data
def load_data():

    data = pd.read_csv("data/raw/synthetic_doner_sales.csv")

    data["date"] = pd.to_datetime(data["date"])

    data = data.sort_values("date").reset_index(drop=True)

    return data


package = load_model()

model = package["model"]

features = package["features"]

df = load_data()


# # --------------------------------
# # Model performance information
# # --------------------------------

# st.sidebar.title("Model Performance")

# st.sidebar.write(
#     f"Model: {package['model_name']}"
# )

# st.sidebar.metric(
#     "Test MAE",
#     f"€{package['mae']:,.2f}"
# )

# st.sidebar.metric(
#     "Test RMSE",
#     f"€{package['rmse']:,.2f}"
# )

# st.sidebar.metric(
#     "Test R²",
#     f"{package['r2']:.3f}"
# )

# st.sidebar.metric(
#     "Test MAPE",
#     f"{package['mape']:.2f}%"
# )

# st.sidebar.caption(
#     "Metrics calculated on the synthetic test dataset."
# )


st.title("Restaurant Revenue Forecasting")

st.markdown(
    """
    ### Daily Revenue Prediction

    Forecast expected daily revenue using historical sales patterns
    and planned business conditions.
    """
)

st.divider()

# --------------------------------
# 3A. Forecasting overview
# --------------------------------

st.subheader("Forecasting Overview")

st.write(
    """
    This tool demonstrates how historical sales data and operational
    information can be used to estimate future restaurant revenue.

    The forecast can support revenue planning and help identify
    expected changes in daily sales.
    """
)

st.divider()


# --------------------------------
# 4. Determine forecast date
# --------------------------------

last_date = df["date"].max()

first_forecastable_date = df["date"].min() + pd.Timedelta(days=7)

selected_date = st.date_input(
    "Select forecast date",
    value=(last_date + pd.Timedelta(days=1)).date(),
    min_value=first_forecastable_date.date()
)

forecast_date = pd.Timestamp(selected_date)

st.info(
    f"Latest available sales data (synthetic dataset): "
    f"{last_date:%d %B %Y}\n\n"
    f"Selected forecast date: {forecast_date:%d %B %Y}\n\n"
    "This prototype uses synthetic data and does not connect "
    "to live restaurant sales records."
)


# --------------------------------
# 5. Collect business conditions
# --------------------------------

st.divider()

st.header("Business Conditions for Selected Date")

col1, col2 = st.columns(2)

with col1:
    promotion = st.selectbox(
        "Promotion active?",
        ["No", "Yes"]
    )

    opening_hours = st.number_input(
        "Opening hours",
        min_value=1,
        max_value=24,
        value=10
    )

    public_holiday = st.selectbox(
        "Public holiday?",
        ["No", "Yes"]
    )

with col2:
    delivery_promotion = st.selectbox(
        "Delivery promotion?",
        ["No", "Yes"]
    )

    weather = st.selectbox(
        "Expected weather",
        ["Sunny", "Cloudy", "Rainy"]
    )

st.divider()


# --------------------------------
# 6. Calculate historical revenue features
# --------------------------------


historical_data = df[df["date"] < forecast_date].copy()

if len(historical_data) < 7:
    st.error("At least seven days of historical sales are required before the selected forecast date.")
    st.stop()

previous_day_revenue = historical_data["daily_revenue"].iloc[-1]

previous_week_same_day_revenue = historical_data["daily_revenue"].iloc[-7]

previous_7_day_avg_revenue = (
    historical_data["daily_revenue"].tail(7).mean()
)


# --------------------------------
# 7. Prepare prediction features
# --------------------------------

input_values = {
    
    "month": forecast_date.month,

    "day_of_month": forecast_date.day,

    "week_of_year": forecast_date.isocalendar().week,

    "quarter": forecast_date.quarter,

    "is_weekend": int(forecast_date.dayofweek in [5, 6]),

    "is_public_holiday": int(public_holiday == "Yes"),

    "promotion_active": int(promotion == "Yes"),

    "delivery_promotion": int(delivery_promotion == "Yes"),

    "opening_hours": opening_hours,

    "previous_day_revenue": previous_day_revenue,

    "previous_week_same_day_revenue": previous_week_same_day_revenue,

    "previous_7_day_avg_revenue": previous_7_day_avg_revenue,

    "weather": weather
}

# Create weekday dummy variables
weekdays = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

for day in weekdays:
    input_values[f"day_{day}"] = int(
        forecast_date.day_name() == day
    )

# Create weather dummy variables if required by the trained model

weather_options = ["Sunny", "Cloudy", "Rainy"]
for condition in weather_options:

    input_values[f"weather_{condition}"] = int(weather == condition)


# Match the exact feature columns used during model training

input_data = pd.DataFrame([input_values])

input_data = input_data.reindex(
    columns=features,
    fill_value=0
)


# --------------------------------
# 8. Historical revenue overview
# --------------------------------

st.subheader("Recent Revenue Performance")

recent_data = historical_data.tail(30)

st.line_chart(
    recent_data.set_index("date")["daily_revenue"]
)


# --------------------------------
# 9. Generate revenue forecast
# --------------------------------

st.subheader("Revenue Prediction")

if st.button("Generate Revenue Forecast"):

    # Generate prediction
    prediction = model.predict(input_data)[0]
    if prediction < 0:
        st.warning(
            "The model generated a negative revenue prediction. "
            "This forecast should not be used."
        )
        st.stop()

    # Calculate typical revenue for this weekday
    weekday_data = historical_data[
    historical_data["date"].dt.dayofweek == forecast_date.dayofweek
    ]["daily_revenue"]

    typical_revenue = weekday_data.tail(8).mean()

    # Calculate difference
    if pd.notna(typical_revenue) and typical_revenue != 0:

        difference = prediction - typical_revenue

        percentage_difference = (
            difference / typical_revenue
        ) * 100

        # Display forecast results
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Predicted Revenue",
            f"€{prediction:,.2f}"
        )

        col2.metric(
            "Typical Weekday Revenue",
            f"€{typical_revenue:,.2f}"
        )

        col3.metric(
            "Difference",
            f"€{difference:,.2f}",
            f"{percentage_difference:+.1f}%"
        )

        # Explain the forecast
        st.subheader("Forecast Explanation")

        if difference > 0:
            st.write(
                f"The predicted revenue is "
                f"€{difference:,.2f} ({percentage_difference:.1f}%) "
                f"above the typical revenue for this weekday."
            )

        elif difference < 0:
            st.write(
                f"The predicted revenue is "
                f"€{abs(difference):,.2f} "
                f"({abs(percentage_difference):.1f}%) "
                f"below the typical revenue for this weekday."
            )

        else:
            st.write(
                "The predicted revenue is equal to the "
                "typical revenue for this weekday."
            )

    else:
        st.warning(
            "There is insufficient historical data to calculate "
            "a typical revenue comparison for this weekday."
        )

    # Display existing historical context
    st.subheader("Historical Revenue Context")

    st.write(
        f"Average revenue over the previous seven days: "
        f"€{previous_7_day_avg_revenue:,.2f}"
    )

    st.write(
        f"Previous day's revenue: "
        f"€{previous_day_revenue:,.2f}"
    )

    st.divider()

st.caption(
    """
    Prototype demonstration using synthetic data.
    Forecasts are illustrative and have not been validated
    against the restaurant's actual sales history.
    """
)
