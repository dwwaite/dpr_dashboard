from pathlib import Path

import polars as pl
import streamlit as st

from lib.elements import ElementPair
from lib.simulator import Simulator

HIT_TRAITS = ['Advantage', 'Disadvantage']
DMG_TRAITS = ['deadly10', 'fatal10', 'fatal12']
DIE_SIZES = [4, 6, 8, 10, 12, 20]

def instantiate_session():

    defaults = {
        # Simulator page - elements, binary, data capture.
        'elements': [ElementPair()],
        'simulator': Simulator(Path('bin/dpr_simulator')),
        'simulations': [],
        # Plotting page
        'colour_map': {},
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def validate_session_state(required_variables: list[str]):

    for variable in required_variables:
        if variable not in st.session_state:
            st.switch_page('app.py')
