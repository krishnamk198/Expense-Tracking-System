import datetime
from unicodedata import category

import requests
import streamlit as st
import pandas as pd
API_URL = "http://127.0.0.1:8000"

def analytic_ui():
    col1 , col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date", value=datetime.date.today(), label_visibility = "collapsed")
    with col2:
        end_date = st.date_input("End Date", value=datetime.date.today(), label_visibility="collapsed")

    if st.button("Get Analysis"):
        payload = {
            "start_date" : start_date.strftime("%Y-%m-%d"),
            "end_date" : end_date.strftime("%Y-%m-%d"),
        }

        response = requests.post(f"{API_URL}/analytics", json=payload)
        if response.status_code != 200:
            st.error("Error getting data")
        else:
            if len(response.json()) == 0:
                st.error("No data")
            else:
                st.success("Successfully retrieved data")
                response_data = response.json()
                # st.write(response_data)
                data = {
                    "Category": list(response_data.keys()),
                    "Total": [response_data[category]["total"] for category in response_data],
                    "Percentage": [response_data[category]["percentage"] for category in response_data],
                }

                df = pd.DataFrame(data)
                df_sorted = df.sort_values(by="Percentage", ascending=False)

                # st.write(df_sorted)

                st.title("Expenses Breakdown By Category")
                st.bar_chart(df_sorted.set_index("Category")["Percentage"], width=0, height=0,use_container_width=True)

                df_sorted["Total"] = df_sorted["Total"].map("{:,.2f}".format)
                df_sorted["Percentage"] = df_sorted["Percentage"].map("{:,.2f}".format)

                st.table(df_sorted)
