import streamlit as st
import numpy as np
import pandas as pd

st.title("Dynamic Pricing Engine Dashboard")

st.sidebar.header("Price Simulation")

price = st.sidebar.slider("Select Price", 80, 130, 100)

competitor_price = st.sidebar.slider("Competitor Price", 80, 130, 100)

promotion = st.sidebar.selectbox("Promotion Active", [0,1])

price_gap = price - competitor_price

demand = 150 - (price_gap * 2) - (price * 0.3) + (promotion * 20)

revenue = price * demand

st.subheader("Predicted Demand")
st.write(demand)

st.subheader("Estimated Revenue")
st.write(revenue)