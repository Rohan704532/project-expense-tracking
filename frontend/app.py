import streamlit as st
from add_update_ui import add_update_tab
from analytics_tab import analytics_tab
from analytics_month import analytics_month

st.title("Expense Manager")

tab1, tab2,tab3 = st.tabs(["Add/Update", "Analytics by category","Analytics by month"])

with tab1:
    add_update_tab()

with tab2:
    analytics_tab()

with tab3:
    analytics_month()