import streamlit as st

def render_sidebar():

    with st.sidebar:
        # Can fill above the navigation step with other details
        #st.markdown('---')
        st.markdown('## Navigation')
        st.page_link('pages/run_simulator.py', label='Run simulator')
        st.page_link('pages/data_manipulator.py', label='Data manipulation')
        st.page_link('pages/plot_results.py', label='Visualise results')
