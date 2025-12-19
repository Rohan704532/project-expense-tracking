import streamlit as st
from datetime import datetime
import requests


API_URL = "http://localhost:8000"

def add_update_tab():
    selected_date = st.date_input(
        "Enter Date",
        datetime(2024, 8, 1),
        label_visibility="collapsed"
    )

    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    existing_expenses = response.json() if response.status_code == 200 else []

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

    # -------------------------------
    # RESET STATE WHEN DATE CHANGES
    # -------------------------------
    if "last_date" not in st.session_state:
        st.session_state.last_date = None

    if st.session_state.last_date != selected_date:
        for i in range(5):
            st.session_state.pop(f"amount_{i}", None)
            st.session_state.pop(f"category_{i}", None)
            st.session_state.pop(f"notes_{i}", None)

        st.session_state.last_date = selected_date

    # -------------------------------
    # PRELOAD SESSION STATE FROM DB
    # -------------------------------
    for i in range(5):
        expenses =[]
        if i < len(existing_expenses):
            st.session_state.setdefault(f"amount_{i}", existing_expenses[i]["amount"])
            st.session_state.setdefault(f"category_{i}", existing_expenses[i]["category"])
            st.session_state.setdefault(f"notes_{i}", existing_expenses[i]["notes"])
        else:
            st.session_state.setdefault(f"amount_{i}", 0.0)
            st.session_state.setdefault(f"category_{i}", "Shopping")
            st.session_state.setdefault(f"notes_{i}", "")

    # -------------------------------
    # FORM UI
    # -------------------------------
    with st.form(key="expense_form"):
        col1, col2, col3 = st.columns(3)
        col1.text("Amount")
        col2.text("Category")
        col3.text("Notes")

        for i in range(5):
            col1, col2, col3 = st.columns(3)

            with col1:
                amount_input = st.number_input(
                    "Amount",
                    min_value=0.0,
                    step=1.0,
                    key=f"amount_{i}",
                    label_visibility="collapsed"
                )

            with col2:
                category_input =st.selectbox(
                    "Category",
                    categories,
                    key=f"category_{i}",
                    label_visibility="collapsed"
                )

            with col3:
                notes_input =st.text_input(
                    "Notes",
                    key=f"notes_{i}",
                    label_visibility="collapsed"
                )
            expenses.append({
                'amount': amount_input,
                'category': category_input,
                'notes': notes_input
            })
        submit_button = st.form_submit_button("Save Expenses")

        if submit_button:
            filtered_expenses = [expense for expense in expenses if expense['amount' ] >0]
            requests.post(f"{API_URL}/expenses/{selected_date}", json=filtered_expenses)
            if response.status_code == 200:
                st.success("Form submitted successfully!")
            else:
                st.error("Failed to update expenses.")
