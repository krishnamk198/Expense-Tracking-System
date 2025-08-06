import streamlit as st

from add_update_ui import add_update_ui
from analytic_ui import analytic_ui

st.title("Expense Management System")

API_URL = "http://127.0.0.1:8000"

add_update_tab, analytic_tab = st.tabs(["Add/Update", "Analytics"])


with add_update_tab:
    add_update_ui()
with analytic_tab:
    analytic_ui()