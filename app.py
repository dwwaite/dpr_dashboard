import streamlit as st
from lib.utilities import instantiate_session

from pages.sidebar import render_sidebar
from pages.splash import render_splash

st.set_page_config(page_title="DPR Simulator", page_icon=":material/home:")

instantiate_session(st.session_state)

render_sidebar()
render_splash()
