import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import joblib

np.random.seed(42)

stores = ["Tesco", "Asda", "Sainsbury's", "Aldi", "Lidl"]
rows = []

# due to lack of real data, i created random 1000 generated examples to train the data on
for _ in range(1000):
    store = np.random.choice(stores)
    hour = np.random.randint(6, 23)
    day_of_week = np.random.randint(0, 7)
    precipitation = round(np.random.uniform(0, 8), 2)
    weather_code = np.random.choice([0, 1, 2, 3])
    event_count = np.random.randint(0, 4)

    wait_time = 4

    if hour in [12, 13, 17, 18, 19]:
        wait_time += 6
    if day_of_week in [5, 6]:
        wait_time += 4
    if precipitation > 4:
        wait_time += 2
    if event_count > 0:
        wait_time += event_count * 3
    if store in ["Tesco", "Asda"]:
        wait_time += 2

    wait_time += np.random.randint(-2, 3)
    wait_time = max(1, wait_time)

    rows.append([store, hour, day_of_week, precipitation, weather_code, event_count, wait_time])

df = pd.DataFrame(rows, columns=[
    "store", "hour", "day_of_week", "precipitation", "weather_code", "event_count", "wait_time"
])

df = pd.get_dummies(df, columns=["store"])

X = df.drop("wait_time", axis=1)
y = df["wait_time"]

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, "queue_model.pkl")
joblib.dump(X.columns.tolist(), "model_columns.pkl")

print("Model trained and saved.")