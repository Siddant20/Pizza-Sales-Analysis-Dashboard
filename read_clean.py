import pandas as pd
import streamlit as st
from pathlib import Path

Base_DIR = Path(__file__).resolve().parent

# cache -> st.cache
@st.cache_data
def read_data(path:str) -> pd.DataFrame: ##Type hinting
    df = pd.read_csv(path)
    return df

@st.cache_data
def clean_data(df:pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed")
    df["order_time"] = pd.to_datetime(df["order_time"], format="mixed").dt.time
 
    # Feature engineering
    df["Order_Day"]    = df["order_date"].dt.day_name()
    df["Order_Month"]  = df["order_date"].dt.month_name()
    df["month_num"]    = df["order_date"].dt.month
    df["Order_Hour"]   = pd.to_datetime(df["order_time"], format="%H:%M:%S").dt.hour
 
    # Categorical ordering so plots sort correctly
    weekdays = ["Sunday", "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday"]
    df["Order_Day"] = pd.Categorical(df["Order_Day"], categories=weekdays, ordered=True)
 
    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    df["Order_Month"] = pd.Categorical(df["Order_Month"], categories=months, ordered=True)
 
    return df

def read__csv_data():
    df_raw = read_data(Base_DIR / "pizza_sales.csv")
    df = clean_data(df_raw)
    return df
