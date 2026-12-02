from pathlib import Path

import polars as pl

from lib.elements import ElementPair
from lib.simulator import Simulator

HIT_TRAITS = ['Advantage', 'Disadvantage']
DMG_TRAITS = ['deadly10', 'fatal10', 'fatal12']
DIE_SIZES = [4, 6, 8, 10, 12, 20]

def instantiate_session(s: st.session):
    # Simulator page - elements, binary, data capture
    if 'elements' not in s:
        s.elements = [ElementPair()]

    if 'simulator' not in s:
        s.simulator = Simulator(Path('bin/dpr_simulator'))

    if 'simulations' not in s:
        s.simulations = []
