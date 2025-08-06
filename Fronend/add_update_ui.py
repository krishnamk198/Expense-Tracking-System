import datetime
import requests
import streamlit as st
from numpy.core.defchararray import title
API_URL = "http://127.0.0.1:8000"

def add_update_ui():
    selected_date = st.date_input("Enter Date", value=datetime.date.today(), label_visibility = "collapsed")
    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    if response.status_code != 200:
        st.error(response.status_code)
    else:
        json_response = response.json()
        st.write(len(json_response))
    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]
    with st.form(key = "Expense Form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.subheader("Amount")
        with col2:
            st.subheader("Category")
        with col3:
            st.subheader("Notes")
        expanses = []
        for i in range(5):
            if i < len(json_response):
                amount = json_response[i]["amount"]
                category = json_response[i]["category"]
                notes = json_response[i]["notes"]
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""
            col1, col2, col3 = st.columns(3)
            with col1:
                amount_input = st.number_input(label = "Amount", value=amount, min_value=0.0, step=1.0, key=f"amount_{i}", label_visibility="collapsed")
            with col2:
                category_input = st.selectbox(label = "Category", options = categories ,index=categories.index(category), key=f"category_{i}", label_visibility="collapsed")
            with col3:
                notes_input = st.text_input(label = "", value=notes, key=f"notes_{i}", label_visibility="collapsed")

            expanses.append(
                {
                    'amount' : amount_input,
                    'category' : category_input,
                    'notes' : notes_input,
                }
            )
        submit_button = st.form_submit_button(label="Submit")
        # st.write(expanses)
        if submit_button:
            filtered_expanses = [expanse for expanse in expanses if expanse['amount'] > 0]
            st.write(filtered_expanses)

            response = requests.post(f"{API_URL}/expenses/{selected_date}", json=filtered_expanses)
            if response.status_code != 200:
                st.error("Failed to submit expense")
            else:
                st.success("Expenses added")