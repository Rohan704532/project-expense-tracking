import streamlit as st
from datetime import datetime
import requests
import pandas as pd


API_URL = "http://localhost:8000"

def analytics_tab():
    col1,col2=st.columns(2)
    with col1:
        start_date=st.date_input("Start Date",datetime(2024,8,1))
    with col2:
        end_date=st.date_input("End Date",datetime(2024,8,5))

    if st.button("Get Analytics"):
        payload={
            "start_date":start_date.strftime("%Y-%m-%d"),
            "end_date":end_date.strftime("%Y-%m-%d"),
        }

        response=requests.post(f"{API_URL}/analytics/",json=payload)
        response=response.json()
        data={
            "Category":list(response.keys()),
            "Total":[response[category]["total"] for category in response],
            "Percentage":[response[category]['percentage'] for category in response]
        }
        df=pd.DataFrame(data)
        df_sorted=df.sort_values(by=['Percentage'],ascending=False)

        st.title("Expense breakdown by category")

        st.bar_chart(data=df_sorted.set_index('Category')['Percentage'],use_container_width=True)

        df_display = df_sorted.copy()

        df_display["Total"] = df_display["Total"].apply(lambda x: f"{x:.2f}")
        df_display["Percentage"] = df_display["Percentage"].apply(lambda x: f"{x:.2f}")

        st.table(df_display)