import numpy as np
import pandas as pd

def generate_data(seed=42):
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2024-01-01", "2026-10-31", freq="D")
    n = len(dates)
    df = pd.DataFrame({"date": dates})
    df["day_of_week"] = df["date"].dt.day_name()
    df["month"] = df["date"].dt.month
    df["is_weekend"] = (df["date"].dt.dayofweek >= 5).astype(int)
    holiday_dates = set(pd.to_datetime([
        "2024-01-01","2024-03-29","2024-04-01","2024-04-27","2024-05-09","2024-05-20","2024-12-25","2024-12-26",
        "2025-01-01","2025-04-18","2025-04-21","2025-04-26","2025-05-29","2025-06-09","2025-12-25","2025-12-26",
        "2026-01-01","2026-04-03","2026-04-06","2026-04-27","2026-05-14","2026-05-25","2026-12-25","2026-12-26"
    ]))
    df["is_public_holiday"] = df["date"].isin(holiday_dates).astype(int)
    df["weather"] = rng.choice(["Sunny", "Cloudy", "Rainy", "Cold"], size=n, p=[0.28, 0.36, 0.24, 0.12])
    df["promotion_active"] = rng.binomial(1, 0.16, size=n)
    df["delivery_promotion"] = rng.binomial(1, 0.08, size=n)
    df["opening_hours"] = np.clip(rng.normal(10.5, 1.2, size=n).round(), 7, 14).astype(int)
    dow_effect = {0: -0.17, 1: -0.12, 2: -0.08, 3: 0.02, 4: 0.20, 5: 0.32, 6: 0.25}
    weather_effect = {"Sunny": 0.03, "Cloudy": 0.00, "Rainy": -0.045, "Cold": -0.025}
    day_index = np.arange(n)
    annual = 0.08 * np.sin(2 * np.pi * day_index / 365.25)
    dow = df["date"].dt.dayofweek.map(dow_effect).to_numpy()
    weather = df["weather"].map(weather_effect).to_numpy()
    promo = df["promotion_active"].to_numpy() * 0.12
    delivery = df["delivery_promotion"].to_numpy() * 0.055
    holiday = df["is_public_holiday"].to_numpy() * 0.035
    hours_effect = (df["opening_hours"].to_numpy() - 10) * 0.035
    trend = 0.00022 * day_index
    latent_orders = 66 * np.exp(dow + annual + weather + promo + delivery + holiday + hours_effect + trend)
    orders = np.maximum(8, rng.poisson(latent_orders)).astype(int)
    aov = np.clip(16.2 - 0.35 * df["promotion_active"].to_numpy() + rng.normal(0, 0.85, n), 11.5, 20.5)
    df["orders"] = orders
    df["average_order_value"] = np.round(aov, 2)
    df["daily_revenue"] = np.round(orders * aov, 2)
    df["previous_day_revenue"] = df["daily_revenue"].shift(1)
    df["previous_week_same_day_revenue"] = df["daily_revenue"].shift(7)
    df["previous_7_day_avg_revenue"] = df["daily_revenue"].shift(1).rolling(7).mean()
    return df.dropna().reset_index(drop=True)

if __name__ == "__main__":
    data = generate_data()
    data.to_csv("synthetic_doner_sales.csv", index=False)
    print(f"Created {len(data):,} daily records.")
