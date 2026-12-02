from typing import Any
import streamlit as st

def simulation_creator(
    label_default: str='Simulation label',
    desc_default: str='',
    btn_label: str='Create record!',
    ) -> tuple[str, str, Any]:

    input_cols = st.columns([0.8, 0.2])

    with input_cols[0]:
        txt_label = st.text_input(
            'Simulation label',
            value=label_default,
            width='stretch'
        )

    with input_cols[1]:
        st.space('small')
        btn_execute = st.button(btn_label, width='stretch')

    txt_description = st.text_area('Simulation description', value=desc_default)

    return txt_label, txt_description, btn_execute

def simulation_display(simulation: Simulation, **kwargs):

     with st.container(border=True):
        st.markdown(f"## {simulation.label}")
        st.caption(simulation.description)
        st.divider()
        
        a, b, c = st.columns(3)
        ac_range = simulation.ac_range()

        a.metric('Armour class', f"{ac_range[0]} - {ac_range[-1]}", border=True)
        b.metric('Iterations', f"{simulation.num_iterations():,}", border=True)
        c.metric('Max. damage', simulation.max_damage(), border=True)

        if simulation.max_damage() > 0:
            gap_to_max = simulation.max_damage() - simulation.average_damage()
            st.metric(
                'Average damage',
                simulation.average_damage(),
                f"{gap_to_max} below maximum",
                chart_data=simulation.sample_damage(),
                chart_type='line',
                border=True
            )
