import time
from pathlib import Path

import polars as pl
import streamlit as st

from lib.elements import ElementPair
from lib.simulation import Simulation
from lib.utilities import DIE_SIZES, DMG_TRAITS, HIT_TRAITS, validate_session_state
from pages.controls import simulation_creator
from pages.sidebar import render_sidebar

st.set_page_config(
    page_title='DPR Simulator',
    page_icon=':material/app_registration:',
    layout='wide',
)

validate_session_state(['elements', 'simulator', 'simulations'])
render_sidebar()

def add_element(hit_details: Dict[str, Any], dmg_details: Dict[str, Any]):
    st.session_state.elements[-1].load_hit_element(**hit_details)
    st.session_state.elements[-1].load_damage_element(**dmg_details)

    st.session_state.elements.append(ElementPair())

def remove_element(i):
    del st.session_state.elements[i]

def render_roll_element(
    i_position: int,
    element: Element|None,
    die_sizes: List[int]=DIE_SIZES,
    trait_options: List[str]=HIT_TRAITS,
    key_prefix: str=''
    ) -> (i32, i32, i32, List[str]):
    '''
    '''

    if element:
        label_value = element.label
        key_value = element.key
        default_n = element.number
        default_s = die_sizes.index(element.size)
        default_m = element.modifier
        default_t = element.traits
        is_active = False
    else:
        label_value = ''
        key_value = i_position
        default_n = 1
        default_s = 0
        default_m = 0
        default_t = []
        is_active = True

    left, middle, right = st.columns([0.3, 0.4, 0.3])

    with left:
        n = st.number_input(
            f"{label_value} die",
            min_value=0, max_value=None,
            value=default_n,
            key=f"n{key_prefix}_{key_value}",
            disabled=not is_active,
        )

    with middle:
        s = st.selectbox(
            'die size',
            die_sizes,
            format_func=lambda x: f"d{x}",
            index=default_s,
            label_visibility='hidden',
            key=f"s{key_prefix}_{key_value}",
            disabled=not is_active,
        )

    with right:
        m = st.number_input(
            'modifiers',
            min_value=0, max_value=None,
            value=default_m,
            label_visibility='hidden',
            key=f"m{key_prefix}_{key_value}",
            disabled=not is_active,
        )

    t = st.segmented_control(
        'Traits',
        options=trait_options,
        selection_mode='multi',
        default=default_t,
        key=f"t{key_prefix}_{key_value}",
        disabled=not is_active,
    )

    return {
        'number': n,
        'size': s,
        'modifier': m,
        'traits': t,
    }

def render_roll_instance(
    i_position: int,
    element_pair: ElementPair,
    divider_block: str='<div class="divider-vertical-line"></div>',
    ):

    left, l_div, middle, r_div, right = st.columns([0.75, 0.05, 0.75, 0.05, 0.2])

    with left:
        hit_details = render_roll_element(
            i_position,
            element_pair.hit_element if element_pair else None,
            key_prefix=f"h{element_pair.key}",
        )

    with l_div:
        st.html(divider_block)

    with middle:
        dmg_details = render_roll_element(
            i_position,
            element_pair.dmg_element if element_pair else None,
            trait_options=DMG_TRAITS,
            key_prefix=f"d{element_pair.key}",
        )

    with r_div:
        st.html(divider_block)

    with right:
        st.space('small')
        if element_pair.is_loaded():
            st.button(
                'Remove me!',
                type='tertiary',
                on_click=remove_element,
                args=(i_position,),
                key=f"b_{element_pair.key}",
            )
        else:
            st.button(
                'Add record!',
                on_click=add_element,
                args=(hit_details, dmg_details,),
                key=f"b_{element_pair.key}",
            )

    st.markdown('---')

st.html(
    '''
    <style>
        .divider-vertical-line {
            border-left: 2px solid rgba(49, 51, 63, 0.2);
            height: 120px;
            margin: auto;
        }
    </style>
    '''
)

st.markdown('# Run the simulator')

for i, element_pair in enumerate(st.session_state.elements):
    render_roll_instance(i, element_pair)

# Create a shorter variable for the persistent session Simulator object
simulator = st.session_state.simulator

txt_label, txt_description, btn_execute = simulation_creator(
    label_default=f"Simulation {len(st.session_state.simulations)+1}"
)

if btn_execute:
    simulator.run(st.session_state.elements)
    st.rerun()

# TODO: Replace this with a form that doesn't keep re-rendering the page
if simulator.is_running():
    with st.spinner("Program is running..."):
        time.sleep(1)
        st.rerun()

elif simulator.return_code() is not None:
    with st.spinner("Collecting results..."):
        st.session_state.simulations.append(Simulation(
            label=txt_label,
            description=txt_description,
            data=simulator.return_result(),
        ))

    st.success('Completed simulation!')
