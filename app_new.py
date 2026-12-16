import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px

st.set_page_config(page_title="Seismic Dashboard", layout="wide")
st.title("🌋 Global Seismic Activity Dashboard")
st.markdown("Real-time Earthquake Analysis - MySQL + Streamlit")

# MySQL Connection
def get_data():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ambimaa@08",
        database="seismic_db"
    )
    query = "SELECT * FROM earthquakes"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

try:
    df = get_data()
    df['time'] = pd.to_datetime(df['time'], errors='coerce', utc=True, format='mixed')


    # KPI ROW
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Quakes", len(df))
    col2.metric("Max Magnitude", f"{df['mag'].max()}")
    col3.metric("Avg Depth", f"{df['depth_km'].mean():.2f} km")
    col4.metric("Countries Affected", df['place'].nunique())

    st.divider()

    # CHART 1 & 2
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("📅 Earthquakes by Year")
        year_df = df.groupby(df['time'].dt.year).size().reset_index(name='count')
        fig = px.bar(year_df, x='time', y='count', color='count')
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.subheader("🌍 Top 10 Active Places")
        top_places = df['place'].value_counts().head(10).reset_index()
        fig2 = px.pie(top_places, values='count', names='place')
        st.plotly_chart(fig2, use_container_width=True)

    # MAP
    st.subheader("🗺️ Earthquake Locations Map")
    st.map(df[['latitude', 'longitude']].dropna().rename(columns={'latitude':'lat','longitude':'lon'}))

    # TABLE
    st.subheader("📊 Recent High Magnitude Quakes")
    st.dataframe(df.sort_values('mag', ascending=False).head(10))

    st.success("Dashboard Connected to MySQL Successfully! ✅")

except Exception as e:
    st.error(f"Error: {e}")
    st.info("Check MySQL password in app.py!")
