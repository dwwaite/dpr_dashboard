from collections import Counter
from dataclasses import dataclass, field
from itertools import chain

import polars as pl

@dataclass
class Simulation:
    label: str
    description: str
    data: pl.DataFrame = field(default_factory=pl.DataFrame)

    def ac_range(self) -> list[int]:
        return (
            self
            .data
            .get_column('Target_AC')
            .unique()
            .sort()
            .to_list()
        )

    def num_iterations(self) -> int:
        return (
            self
            .data
            .get_column('Iteration')
            .max()
        )

    def average_damage(self) -> float:
        return (
            self
            .data
            .get_column('Total_damage')
            .median()
        )

    def max_damage(self) -> int:
        return (
            self
            .data
            .get_column('Total_damage')
            .max()
        )

    def sample_damage(self, sampling_rate=1_000) -> list[int]:
        return (
            self
            .data
            .get_column('Total_damage')
            .sample(sampling_rate, shuffle=False)
            .to_list()
        )

    @staticmethod
    def find_max_damage(simulations: list['Simulation']) -> int:
        if len(simulations) == 0:
            return None

        dmg_values = [s.max_damage() for s in simulations]
        return max(dmg_values)

    @staticmethod
    def find_max_iterations(simulations: list['Simulation']) -> int:
        if len(simulations) == 0:
            return None

        dmg_values = [s.num_iterations() for s in simulations]
        return max(dmg_values)

    @staticmethod
    def resolve_ac_range(simulations: list['Simulation']) -> list[int]:
        if len(simulations) == 0:
            return None

        ac_ranges = [ac for ac in chain(*simulations)]
        return sorted(set(ac_ranges))

    @staticmethod
    def resolve_common_iterations(simulations: list[Simulation]) -> int:
        if len(simulations) == 0:
            return None

        iter_counts = [s.num_iterations() for s in simulations]
        return min(iter_counts)

    @staticmethod
    def resolve_common_columns(simulations: list[Simulation]) -> list[str]:
        if len(simulations) == 0:
            return None

        column_stack = [s.data.columns for s in simulations]
        column_count = Counter([col for col in chain(*column_stack)])

        return [k for k, v in column_count.items() if v == len(simulations)]
