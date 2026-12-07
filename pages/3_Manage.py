
import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    get_all_records,
    add_record,
    update_record,
    delete_record
)
from app_model.session import require_login

st.set_page_config(page_title="Manage COVID-19 Data", layout="wide")

require_login()

st.title("Manage COVID-19 Data")

conn = connect_database()
df = get_all_records(conn)

add_tab, edit_tab, delete_tab = st.tabs(
    ["Add Record", "Edit Record", "Delete Record"]
)

with add_tab:
    st.subheader("Add a new record")

    with st.form("add_form"):
        country = st.text_input("Country")
        continent = st.text_input("Continent")
        cases = st.number_input("Cases", min_value=0, step=1)
        deaths = st.number_input("Deaths", min_value=0, step=1)
        recovered = st.number_input("Recovered", min_value=0, step=1)
        tests = st.number_input("Tests", min_value=0, step=1)
        population = st.number_input("Population", min_value=0, step=1)
        active = st.number_input("Active cases", min_value=0, step=1)

        submitted = st.form_submit_button("Add Record")

    if submitted:
        if not country.strip() or not continent.strip():
            st.error("Country and continent are required.")
        else:
            values = {
                "country": country.strip(),
                "continent": continent.strip(),
                "cases": cases,
                "deaths": deaths,
                "recovered": recovered,
                "tests": tests,
                "population": population,
                "active": active
            }

            add_record(conn, values)
            st.success("Record added successfully.")


with edit_tab:
    st.subheader("Edit an existing record")

    row_id = st.selectbox(
        "Select record",
        df["row_id"].tolist(),
        format_func=lambda i: str(i) + " - " +
        df.loc[df["row_id"] == i, "country"].iloc[0],
        key="edit_id"
    )

    column = st.selectbox(
        "Select column",
        [c for c in df.columns if c != "row_id"]
    )

    if column in ["country", "continent"]:
        value = st.text_input("New value")
    else:
        value = st.number_input("New value", min_value=0, step=1)

    if st.button("Update Record"):
        updated = update_record(conn, row_id, column, value)
        if updated:
            st.success("Record updated successfully.")
        else:
            st.error("Record not found.")


with delete_tab:
    st.subheader("Delete a record")

    delete_id = st.selectbox(
        "Select record to delete",
        df["row_id"].tolist(),
        format_func=lambda i: str(i) + " - " +
        df.loc[df["row_id"] == i, "country"].iloc[0],
        key="delete_id"
    )

    confirm = st.checkbox("I confirm that I want to delete this record.")

    if st.button("Delete Record"):
        if confirm:
            deleted = delete_record(conn, delete_id)
            if deleted:
                st.success("Record deleted successfully.")
            else:
                st.error("Record not found.")
        else:
            st.warning("Please confirm before deleting.")

conn.close()
