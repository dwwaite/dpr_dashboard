import polars as pl
import streamlit as st

from lib.simulation import Simulation
from lib.utilities import instantiate_session
from pages.controls import simulation_creator, simulation_display
from pages.sidebar import render_sidebar

st.set_page_config(page_title="DPR Simulator", page_icon=":material/dataset:")
instantiate_session(st.session_state)
render_sidebar()

st.markdown('# Upload, merge, and modify results')

# Submit new data
with st.expander('Upload previous simulation', expanded=False):
    uploaded_file = st.file_uploader(
        'Add new simulation record',
        type='parquet',
        accept_multiple_files=False,
        help=None,
        width='stretch',
        # Set a changing key so that the control is blanked on each reset
        key=f"upload_{len(st.session_state.simulations)}"
    )

    txt_label, txt_description, btn_upload = simulation_creator(
        label_default=f"Uploaded {len(st.session_state.simulations)+1}",
        btn_label='Upload!'
    )

if btn_upload:
    if uploaded_file is not None:
        df = pl.read_parquet(uploaded_file)
        st.session_state.simulations.append(Simulation(
            label=txt_label,
            description=txt_description,
            data=df,
        ))

        st.rerun()

# Configure existing data
selected_simulations = st.multiselect(
    'Select data',
    st.session_state.simulations,
    format_func=lambda x: x.label
)

if len(st.session_state.simulations) > 0:
    tab1, tab2, tab3 = st.tabs(['Display', 'Aggregate', 'Modify'])

    with tab1:
        max_iterations = Simulation.find_max_iterations(st.session_state.simulations)
        max_damage = Simulation.find_max_damage(st.session_state.simulations)

        for simulation in selected_simulations:
            simulation_display(simulation, max_damage=max_damage, max_iterations=max_iterations)

    with tab2:
        st.markdown('## Not yet implemented!')

    with tab3:
        st.markdown('## Not yet implemented!')
