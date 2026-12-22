from pathlib import Path

import polars as pl
import streamlit as st
from lib.utilities import instantiate_session

from pages.sidebar import render_sidebar
from pages.splash import render_splash

st.set_page_config(page_title="DPR Simulator", page_icon=":material/home:")

instantiate_session()

render_sidebar()

# Shortcut for speed-loading data for testing
with st.sidebar:

    st.markdown('---')
    st.markdown('### Import test data')

    demo_data = [
        Path('resources/PF2e_martials.parquet'),
        Path('resources/PF2e_druids.parquet'),
    ]

    selection = st.selectbox(
        'Demo data',
        demo_data,
        format_func=lambda x: x.name,
        index=None,
    )

    if st.button('Import!') and selection:
        from lib.simulation import Simulation

        st.session_state.simulations.append(
            Simulation(
                label=selection.name,
                description='Merge of several input files to give variation',
                data=pl.read_parquet(selection),
            )
        )

render_splash()
