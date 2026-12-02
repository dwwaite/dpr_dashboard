import streamlit as st
from pages.sidebar import render_sidebar

st.set_page_config(page_title="DPR Simulator", page_icon=":material/chart_data:")

render_sidebar()

st.markdown('# Plot Results')
st.markdown('## Not yet implemented!')
