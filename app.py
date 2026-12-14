import streamlit as st
import pandas as pd
import numpy as np

st.title("Hello world:  This is my first streamlit app")

st.set_page_config(page_title="My app", page_icon="🎨", layout="wide")

st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}
h1 {
    color: #155eef !important;
}
.stButton > button {
    background-color: #155eef;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title(": Mister Thanakorn Phongphet ID 683020572-7")