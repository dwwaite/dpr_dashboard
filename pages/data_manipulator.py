import polars as pl
import streamlit as st

from lib.simulation import Simulation
from lib.utilities import validate_session_state
from pages.controls import simulation_creator, simulation_display
from pages.sidebar import render_sidebar

st.set_page_config(
    page_title='DPR Simulator',
    page_icon=':material/dataset:',
)

validate_session_state(['simulations'])
render_sidebar()

#region Sub-displays

def render_uploader():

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

def render_displayer():
    selected_simulations = st.multiselect(
        'Select data',
        st.session_state.simulations,
        format_func=lambda x: x.label
    )

    for simulation in selected_simulations:
        simulation_display(simulation, max_damage=max_damage, max_iterations=max_iterations)

def render_merger():
    merge_simulations = st.pills(
        'Select data',
        st.session_state.simulations,
        format_func=lambda x: x.label,
        selection_mode='multi'
    )

    selected_columns = st.segmented_control(
        'Columns',
        Simulation.resolve_common_columns(st.session_state.simulations),
        selection_mode='multi'
    )

    selected_iterations = st.slider(
        'Iterations',
        min_value=1,
        max_value=Simulation.find_max_iterations(st.session_state.simulations),
        value=Simulation.resolve_common_iterations(st.session_state.simulations),
        step=1_000,
        format="%,d",
    )

    if len(merge_simulations) > 1:

        sub_cols = st.columns(2)

        with sub_cols[0]:
            apply_labels = st.toggle('Apply input labels on merge', value=True)

        with sub_cols[1]:
            remove_old = st.toggle('Remove old simulations', value=True)

        merge_label, merge_description, btn_merge = simulation_creator(
            label_default='Merged simulations',
            desc_default=f"Merged inputs: {', '.join([s.label for s in merge_simulations])}",
            btn_label='Merge inputs!',
        )

        if btn_merge:
            s = Simulation.combine_simulations(
                merge_simulations,
                merge_label,
                merge_description,
                restrict_columns=selected_columns if selected_columns else None,
                max_iterations=selected_iterations,
                apply_labels=apply_labels,
            )
            st.session_state.simulations.append(s)

            if remove_old:
                for old_simulation in merge_simulations:
                    st.session_state.simulations.remove(old_simulation)

            st.rerun()

def render_modifier():
    st.markdown('## Not yet implemented!')

#endregion

st.markdown('# Upload, merge, and modify results')

render_uploader()

if len(st.session_state.simulations) > 0:
    tab1, tab2, tab3 = st.tabs(['Display', 'Aggregate', 'Modify'])

    max_iterations = Simulation.find_max_iterations(st.session_state.simulations)
    max_damage = Simulation.find_max_damage(st.session_state.simulations)

    with tab1:
        render_displayer()

    with tab2:
        render_merger()

    with tab3:
        render_modifier()
