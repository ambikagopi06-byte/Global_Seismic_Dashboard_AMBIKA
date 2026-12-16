import pandas as pd
import re

# 1. Raw file ah padikkuthu
df = pd.read_csv("earthquakes_raw.csv", encoding='latin1')
print(f"Raw shape: {df.shape}")

# 2. Time convert
df["time"] = pd.to_datetime(df["time"], errors="coerce")
df["updated"] = pd.to_datetime(df["updated"], errors="coerce")

# 3. Regex - Sir main ah ketta logic (Country extract)
def extract_country(place):
    if pd.isna(place) or str(place) == "Unknown":
        return "Unknown"
    # Eg: "10 km SSW of California" -> last la irukura country/region edukka
    m = re.search(r",\s*([^,]+)$", str(place))
    return m.group(1).strip() if m else str(place).strip()

df["country"] = df["place"].apply(extract_country)

# 4. Derived columns - year, month, day, hour
df["year"] = df["time"].dt.year
df["month"] = df["time"].dt.month
df["day"] = df["time"].dt.day
df["day_of_week"] = df["time"].dt.day_name()
df["hour"] = df["time"].dt.hour

# 5. Category - Depth & Magnitude
df["depth_category"] = df["depth_km"].apply(
    lambda x: "Shallow" if x < 70 else "Intermediate" if x < 300 else "Deep" if pd.notna(x) else "Unknown"
)
df["magnitude_category"] = df["mag"].apply(
    lambda x: "Low" if x < 5 else "Moderate" if x < 6 else "Strong" if x < 7 else "Major" if pd.notna(x) else "Unknown"
)

# 6. Numeric cleaning - missing ah median vechu fill pannuthu
for col in ["mag","depth_km","sig","tsunami","nst","dmin","rms","gap","magError","depthError","magNst"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)

# 7. Text cleaning
for col in ["magType","status","type","net","locationSource","magSource","country"]:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip().str.lower()

# Final save
df.to_csv("earthquakes_cleaned_NEW.csv", index=False, encoding='latin1')
print(f"Cleaning completed! Final shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(df[['place','mag','country','depth_category','magnitude_category']].head())