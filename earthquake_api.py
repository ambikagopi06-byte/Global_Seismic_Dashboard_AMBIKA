import requests
import pandas as pd
from datetime import datetime

URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

start_date = "2021-01-01"
end_date = "2026-01-01"

params = {
    "format": "geojson",
    "starttime": start_date,
    "endtime": end_date,
    "minmagnitude": 4.5,
    "limit": 20000
}

response = requests.get(URL, params=params, timeout=60)

if response.status_code == 200:
    data = response.json()
    print("Data retrieved successfully")
else:
    raise Exception(f"API Error: {response.status_code}")

records = []

for feature in data["features"]:
    prop = feature["properties"]
    geometry = feature["geometry"]

    coordinates = geometry["coordinates"]

    records.append({
        "id": feature["id"],
        "time": pd.to_datetime(prop["time"], unit="ms"),
        "updated": pd.to_datetime(prop["updated"], unit="ms"),
        "latitude": coordinates[1],
        "longitude": coordinates[0],
        "depth_km": coordinates[2],
        "mag": prop.get("mag"),
        "magType": prop.get("magType"),
        "place": prop.get("place"),
        "status": prop.get("status"),
        "tsunami": prop.get("tsunami"),
        "sig": prop.get("sig"),
        "net": prop.get("net"),
        "nst": prop.get("nst"),
        "dmin": prop.get("dmin"),
        "rms": prop.get("rms"),
        "gap": prop.get("gap"),
        "magError": prop.get("magError"),
        "depthError": prop.get("depthError"),
        "magNst": prop.get("magNst"),
        "locationSource": prop.get("sources"),
        "magSource": prop.get("magSource"),
        "types": prop.get("types"),
        "ids": prop.get("ids"),
        "sources": prop.get("sources"),
        "type": prop.get("type")
    })

df = pd.DataFrame(records)

print("Rows:", df.shape[0])
print(df.head())

df.to_csv("earthquakes.csv", index=False)

print("CSV saved successfully.")