import streamlit as st

with st.sidebar:
    st.header("About")

st.write("Hello world")
st.header("This is header", divider="red")

st.markdown("This is markdown")

st.subheader("st.columns")
col1, col2 = st.columns(2)
with col1:
    x = st.slider("Choose value", 1, 20)
with col2:
    st.write("The selected value is :blue[**x**] is ", x)

import pandas as pd
from numpy.random import default_rng as rng
st.subheader("st.area_chart")
df = pd.DataFrame(rng(0).standard_normal((20, 3)), columns=["a", "b", "c"])
st.area_chart(df)
