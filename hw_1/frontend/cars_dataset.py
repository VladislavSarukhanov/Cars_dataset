import streamlit as st
import pandas as pd
import requests


url = 'http://127.0.0.1:8000'

@st.cache_data(ttl=600)
def get_data() -> pd.DataFrame:
    data = requests.get(f'{url}/load_data')
    return pd.DataFrame(data.json())

@st.cache_data(ttl=3600, max_entries=10)
def new_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['vehicle_age'] = 2026 - df['model_year']
    df["avg_market_price"] = round(df[['current_market_price', 'listing_price', 'dealer_price', 'private_seller_price']].mean(axis=1), 2)
    df["depreciation"] = round((df["avg_market_price"] / df["original_price"] - 1) * 100, 2)
    return df

st.session_state["df"] = new_columns(get_data())

pg = st.navigation([
    st.Page('pages/page1.py', title='Начальная страница'),
    st.Page('pages/page2.py', title='Вторая страница')     
], position='hidden')

pg.run()