
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="COVID-19 Data", layout="wide")

require_login()

st.title("COVID-19 Data")

conn = connect_database()
df = get_all_records(conn)
conn.close()

st.write(f"Total records: {len(df)}")

search = st.text_input("Search by country")

if search:
    df = df[df["country"].str.contains(search, case=False, na=False)]

sort_column = st.selectbox("Sort by", df.columns.tolist())

ascending = st.checkbox("Ascending order", value=True)

df = df.sort_values(sort_column, ascending=ascending)

st.dataframe(df)
