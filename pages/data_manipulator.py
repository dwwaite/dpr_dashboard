import streamlit as st
from pages.sidebar import render_sidebar

st.set_page_config(page_title="DPR Simulator", page_icon=":material/dataset:")

render_sidebar()

st.markdown('# MERGE, MODIFY, AND REORDER RESULTS!')
