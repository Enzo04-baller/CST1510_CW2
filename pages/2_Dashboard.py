
import streamlit as st
from app_model.covid_data import CovidData
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="COVID-19 Dashboard", layout="wide")

require_login()

st.title("COVID-19 Dashboard")

conn = connect_database()
df = get_all_records(conn)
conn.close()

continents = sorted(df["continent"].dropna().unique())

selected = st.selectbox(
    "Select continent",
    ["All"] + continents
)

if selected != "All":
    df = df[df["continent"] == selected]

covid = CovidData(df)
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Cases", f"{covid.total_cases():,.0f}")
col2.metric("Total Deaths", f"{covid.total_deaths():,.0f}")
col3.metric("Total Recovered", f"{df['recovered'].sum():,.0f}")
col4.metric("Active Cases", f"{df['active'].sum():,.0f}")

st.caption("Statistics from the imported COVID-19 dataset.")

st.subheader("Top 10 Countries by COVID-19 Cases")

top_cases = df.nlargest(10, "cases")
st.bar_chart(top_cases.set_index("country")["cases"])

st.subheader("Top 10 Countries by Deaths")

top_deaths = df.nlargest(10, "deaths")
st.bar_chart(top_deaths.set_index("country")["deaths"])

st.subheader("Cases by Continent")

continent_data = df.groupby("continent")["cases"].sum()
st.bar_chart(continent_data)
