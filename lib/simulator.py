import tempfile
import uuid
from dataclasses import dataclass
from subprocess import PIPE, STDOUT, Popen
from pathlib import Path
from typing import Optional

import polars as pl

from lib.elements import ElementPair

class Simulator():
    ''' Handles the interaction with dpr_simulator executable and organises the return sampling rate to
        keep memory usage manageable.
    '''

    def __init__(self, exec_path: Path, sampling_rate: float=0.1):

        self._exec_path = exec_path
        self._sampling_rate = sampling_rate
        self._tmp_dir = tempfile.TemporaryDirectory()
        self._output_file: Optional[Path] = None

        self._process: Optional[Popen] = None
        self._return_code: Optional[int] = None
        self._stdout: str = ""

        if not self._exec_path.is_file():
            raise FileNotFoundError(f"Unable to access rule location for executable {_exec_path.name}.")

    def _build_command(self, element_pairs: List[ElementPair]) -> List[str]:
        self._output_file = Path(self._tmp_dir.name) / f"{uuid.uuid4()}.parquet"

        # Extract the roll representations into lists for the hit and damage instances
        hit_array = []
        dmg_array = []
        for element_pair in element_pairs:
            hit_elem, dmg_elem = element_pair.produce_results()
            hit_array.append(hit_elem)
            dmg_array.append(dmg_elem)

        return [
            self._exec_path,
            '--to-hit',
            ','.join(hit_array),
            '--weapon-details',
            ','.join(dmg_array),
            '--n-threads',
            '4',
            '--output',
            self._output_file
        ]

    def run(self, element_pairs: List[ElementPair]) -> int:
        ''' TO DO...
        '''

        command = self._build_command(element_pairs)
        self._return_code = None
        self._stdout = ""

        self._process = Popen(
            command,
            stdout=PIPE,
            stderr=STDOUT,
            text=True,
            bufsize=1,
        )

        return self._process.pid

    def is_running(self) -> bool:
        ''' TODO: Update this to return usage % when called rather than the bool value
        '''

        # If the run() command hasn't been called yet _process instatiates as None
        if self._process is None:
            return False

        # Otherwise, if _process is called but _return_code is not set yet try to set it
        # using poll(). If _process is still running, poll() returns None so this step
        # does not progress.
        if self._return_code is None:
            self._return_code = self._process.poll()

            # If _process has completed then _return_code is set.
            # Consume the stdout and reap the child process
            if self._return_code is not None:
                if self._process.stdout is not None:
                    self._stdout = self._process.stdout.read()
                    self._process.stdout.close()

                self._process.wait()

        return self._return_code is None

    def return_code(self) -> int:
        # Call the is_running() function to ensure creation of the _return_code variable
        self.is_running()
        return self._return_code

    def return_result(self) -> pl.DataFrame:

        if self._process is None:
            raise RuntimeError('Process has not yet been run!')

        if self.is_running():
            raise RuntimeError('Process is still running!')

        if self._return_code != 0:
            raise RuntimeError(
                f"Process failed with exit code {self._return_code}:\n"
                f"{self._stdout}"
            )

        if self._output_file is None or not self._output_file.exists():
            raise FileNotFoundError(
                f"Expected output file does not exist: {self._output_file}"
            )

        return (
            pl
            .scan_parquet(self._output_file)
            .group_by('Target_AC')
            .agg(pl.all().sample(fraction=self._sampling_rate))
            .explode(pl.all().exclude('Target_AC'))
            .collect()
        )
