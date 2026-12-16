import requests
import pandas as pd

url = "https://earthquake.usgs.gov/fdsnws/event/1/query"

params = {
    "format": "geojson",
    "starttime": "2024-01-01",
    "endtime": "2025-01-01",
    "minmagnitude": 4.5
}

response = requests.get(url, params=params)
data = response.json()

print(f"Total earthquakes from API: {data['metadata']['count']}")

records = []
for feature in data['features']:
    props = feature['properties']
    geom = feature['geometry']['coordinates']

    records.append({
        "id": feature['id'],
        "time": pd.to_datetime(props.get('time'), unit='ms'),
        "updated": pd.to_datetime(props.get('updated'), unit='ms'),
        "latitude": geom[1],
        "longitude": geom[0],
        "depth_km": geom[2],
        "mag": props.get('mag'),
        "magType": props.get('magType'),
        "place": props.get('place'),
        "status": props.get('status'),
        "tsunami": props.get('tsunami'),
        "sig": props.get('sig'),
        "net": props.get('net'),
        "nst": props.get('nst'),
        "dmin": props.get('dmin'),
        "rms": props.get('rms'),
        "gap": props.get('gap'),
        "magError": props.get('magError'),
        "depthError": props.get('depthError'),
        "magNst": props.get('magNst'),
        "locationSource": props.get('locationSource'),
        "magSource": props.get('magSource'),
        "types": props.get('types'),
        "ids": props.get('ids'),
        "sources": props.get('sources'),
        "type": props.get('type')
    })

df = pd.DataFrame(records)
df.to_csv("earthquakes_raw.csv", index=False, encoding='latin1')

print(f"API la irunthu {len(df)} records eduthachu! 26 columns irukku!")
print(df.head())
print(df.columns.tolist())==