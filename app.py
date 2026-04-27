# importing requirements
from flask import Flask, render_template, request, redirect, session, url_for
import mysql.connector
from datetime import datetime, timedelta
import requests
import joblib
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

# events api
TICKETMASTER_API_KEY = os.getenv("TICKETMASTER_API_KEY")

# machine learning data
model = joblib.load("queue_model.pkl")
model_columns = joblib.load("model_columns.pkl")

app = Flask(__name__)
app.secret_key = os.getenv("app.secret_key")

# connecting to mysql
def get_db_connection():
    conn = mysql.connector.connect(
        host=os.getenv("db_host"),
        user=os.getenv("db_user"),
        password=os.getenv("db_password"),
        database=os.getenv("db_database")
    )
    return conn

# getting current weather using open-meteo
def get_weather(latitude, longitude):
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        f"&current=temperature_2m,precipitation,weather_code"
    )
    
    response = requests.get(url)
    data = response.json()
    current = data.get("current", {})
    
    temperature = current.get("temperature_2m")
    precipitation = current.get("precipitation")
    weather_code = current.get("weather_code")
    
    return temperature, precipitation, weather_code

# getting nearby events using ticketmaster
def get_nearby_events(area, visit_time):
    url = "https://app.ticketmaster.com/discovery/v2/events.json"
    
    visit_dt = datetime.strptime(visit_time, "%Y-%m-%dT%H:%M")
    start_time = (visit_dt - timedelta(hours=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    end_time = (visit_dt + timedelta(hours=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    
    coords = {
        "Greenwich": (51.4826, -0.0077),
        "Charlton": (51.4866, 0.0365),
        "Lewisham": (51.4657, -0.0126),
        "Bermondsey": (51.4981, -0.0634),
        "Rotherhithe": (51.5009, -0.0527),
        "Greenwich Peninsula": (51.5010, 0.0041),
        "North Greenwich": (51.5000, 0.0039),
        "New Cross": (51.4787, -0.0317),
        "Deptford": (51.4839, -0.0228),
    }
    
    lat, lon = coords.get(area, (51.4826, -0.0077))
    
    try:
        params = {
            "apikey": TICKETMASTER_API_KEY,
            "latlong": f"{lat},{lon}",
            "radius": "3",
            "unit": "km",
            "size": 5,
            "startDateTime": start_time,
            "endDateTime": end_time
        }
        
        response = requests.get(url, params=params)
        data = response.json()
        events = data.get("_embedded", {}).get("events", [])
        
        event_count = len(events)
        
        event_names = []
        for event in events[:3]:
            name = event.get("name", "Event found")
            date = event.get("dates", {}).get("start", {}).get("localDate", "")
            if date:
                event_names.append(f"{name} ({date})")
            else:
                event_names.append(name)
        
        if event_names:
            event_name = "; ".join(event_names)
        else:
            event_name = "No nearby event found"
        
        return event_count, event_name
    
    except:
        return 0, "No nearby event found"

# making ML predictions
def predict_wait_time_ml(store_name, visit_time, precipitation, weather_code, event_count):
    visit_dt = datetime.strptime(visit_time, "%Y-%m-%dT%H:%M")
    hour = visit_dt.hour
    day_of_week = visit_dt.weekday()
    
    # handle None values
    precipitation = precipitation if precipitation is not None else 0.0
    weather_code = weather_code if weather_code is not None else 0
    event_count = event_count if event_count is not None else 0
    
    input_data = {
        "hour": hour,
        "day_of_week": day_of_week,
        "precipitation": precipitation,
        "weather_code": weather_code,
        "event_count": event_count
    }
    
    for col in model_columns:
        if col.startswith("store_"):
            input_data[col] = 0
    
    store_col = f"store_{store_name}"
    if store_col in input_data:
        input_data[store_col] = 1
    
    input_df = pd.DataFrame([input_data])
    input_df = input_df.reindex(columns=model_columns, fill_value=0)
    
    predicted_minutes = round(model.predict(input_df)[0])
    
    if predicted_minutes <= 8:
        label = "Quiet"
        wait_time = f"{predicted_minutes}-{predicted_minutes + 3} minutes"
    elif predicted_minutes <= 15:
        label = "Moderate"
        wait_time = f"{predicted_minutes}-{predicted_minutes + 4} minutes"
    else:
        label = "Busy"
        wait_time = f"{predicted_minutes}-{predicted_minutes + 5} minutes"
    
    reasons = []
    
    if hour in [12, 13, 17, 18, 19]:
        reasons.append("it is during a typically busy shopping period")
    
    if day_of_week in [5, 6]:
        reasons.append("it is a weekend")
    
    if precipitation > 4:
        reasons.append("heavy rain is expected")
    elif precipitation > 0:
        reasons.append("some rain is expected")
    
    if event_count > 0:
        reasons.append(f"{event_count} nearby event(s) were found")
    
    if not reasons:
        reasons.append("no major weather or event disruption is expected")
    
    reason = "This prediction suggests " + label.lower() + " conditions because " + ", ".join(reasons) + "."
    
    return wait_time, label, reason

# home page
@app.route("/")
def home():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, area FROM stores ORDER BY area, name")
    stores = cursor.fetchall()
    conn.close()
    
    favourite_ids = session.get("favourites", [])
    
    return render_template("index.html", stores=stores, favourite_ids=favourite_ids)

# favourites page
@app.route("/favourites")
def favourites():
    favourite_ids = session.get("favourites", [])
    
    if not favourite_ids:
        return render_template("favourites.html", favourite_stores=[])
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    placeholders = ','.join(['%s'] * len(favourite_ids))
    query = f"SELECT id, name, area FROM stores WHERE id IN ({placeholders}) ORDER BY area, name"
    cursor.execute(query, tuple(favourite_ids))
    favourite_stores = cursor.fetchall()
    conn.close()
    
    return render_template("favourites.html", favourite_stores=favourite_stores)

# prediction route
@app.route("/predict", methods=["POST"])
def predict():
    store_id = request.form.get("store")
    visit_time = request.form.get("visit_time")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name, area, latitude, longitude FROM stores WHERE id = %s", (store_id,))
    store = cursor.fetchone()
    conn.close()
    
    if store is None:
        return "Store not found."
    
    temperature, precipitation, weather_code = get_weather(store[2], store[3])
    event_count, event_name = get_nearby_events(store[1], visit_time)
    
    wait_time, label, reason = predict_wait_time_ml(
        store[0],
        visit_time,
        precipitation,
        weather_code,
        event_count
    )
    
    prediction = {
        "store_id": store_id,
        "store": store[0],
        "area": store[1],
        "visit_time": visit_time,
        "predicted_wait": wait_time,
        "label": label,
        "reason": reason,
        "temperature": temperature,
        "precipitation": precipitation,
        "weather_code": weather_code,
        "event_count": event_count,
        "event_name": event_name
    }
    
    return render_template("result.html", prediction=prediction)

# add favourite
@app.route("/add_favourite/<int:store_id>", methods=["POST"])
def add_favourite(store_id):
    favourites = session.get("favourites", [])
    
    if store_id not in favourites:
        favourites.append(store_id)
    
    session["favourites"] = favourites
    return redirect(url_for("home"))

# remove favourite
@app.route("/remove_favourite/<int:store_id>", methods=["POST"])
def remove_favourite(store_id):
    favourites = session.get("favourites", [])
    
    if store_id in favourites:
        favourites.remove(store_id)
    
    session["favourites"] = favourites
    return redirect(url_for("favourites"))

if __name__ == "__main__":
    app.run(debug=True)