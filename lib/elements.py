import uuid
from dataclasses import dataclass

import streamlit as st

@dataclass
class Element():
    key: str
    number: int
    size: int
    modifier: int
    traits: list
    label: str

    def __init__(self, number: i32, size: i32, modifier: i32, traits: List[str], label: str):
        self.key = uuid.uuid4()
        self.number = number
        self.size = size
        self.modifier = modifier
        self.traits = traits
        self.label = label

    def __str__(self) -> str:
        return (
            f"Element(number={self.number}, size={self.size}, modifier={self.modifier}, "
            f"traits={self.traits}, label={self.label})"
        )

    def produce_value(self) -> str:
        '''
        '''

        die_expr = f"{self.number}d{self.size}+{self.modifier}"
        trait_exp = ''.join([f"[{trait}]" for trait in self.traits])

        return die_expr + trait_exp

@dataclass
class ElementPair():
    key = str
    hit_element: Element
    dmg_element: Element

    def __init__(self):
        self.key = uuid.uuid4()
        self.hit_element = None
        self.dmg_element = None

    def produce_results(self) -> Tuple[str, str]:
        '''
        '''

        return (
            self.hit_element.produce_value() if self.hit_element else '',
            self.dmg_element.produce_value() if self.dmg_element else ''
        )

    def load_hit_element(self, number: i32=1, size: i32=20, modifier: i32=0, traits: List[str]=[]):
        '''
        '''
        self.hit_element = Element(number, size, modifier, traits, 'Hit')

    def load_damage_element(self, number: i32=1, size: i32=8, modifier: i32=0, traits: List[str]=[]):
        '''
        '''
        self.dmg_element = Element(number, size, modifier, traits, 'Damage')

    def is_loaded(self) -> bool:
        '''
        '''
        return self.hit_element is not None and self.dmg_element is not None
