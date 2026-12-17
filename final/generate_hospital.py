import os
from datetime import date

import streamlit as st
import pandas as pd

CSV_FILE = "hospital.csv"
COLUMNS = ["id", "pasintno", "name", "date"]


def load_hospital():
    """Read existing hospital records; return an empty table if the file is missing/empty."""
    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        return pd.read_csv(CSV_FILE)
    return pd.DataFrame(columns=COLUMNS)


hospital_df = load_hospital()

st.title("Hospital")
st.caption("Fill the details below!!")

hospital_id = st.number_input("Hospital id", min_value=100, step=1)
pasintno = st.number_input("Patient no", min_value=1, step=1, format="%d")
nae = st.text_input("Patient name")

if st.button("Add hospital record"):
    if name.strip():
        if int(hospital_id) in hospital_df["id"].astype(int).values:
            st.error("This hospital id already exists. Use a different id.")
        else:
            new_row = pd.DataFrame({
                "id": [int(hospital_id)],
                "pasintno": [int(pasintno)],
                "name": [name.strip()],
                "date": [date.today().isoformat()],
            })

            hospital_df = pd.concat([hospital_df, new_row], ignore_index=True)
            hospital_df.to_csv(CSV_FILE, index=False)

            st.success("Hospital record added successfully")
            st.dataframe(hospital_df)
    else:
        st.error("Please fill all the details")
