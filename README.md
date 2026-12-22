# DPR Dashboard

A streamlit dashboard for running and viewing outputs from the [dpr_simulator](https://github.com/dwwaite/dpr_simulator).

---

## Building data for test cases

```python
import glob
from pathlib import Path
import polars as pl

# Martial/melee comparison
data = []
for cls in ['Barbarian', 'Fighter', 'Alchemist']:
    for p in glob.glob(f"dpr_simulator/resources/{cls}.*.parquet"):
        data.append(
            pl
            .scan_parquet(p)
            .head(1_000)
            .with_columns(Label=pl.lit(cls))
            .collect()
        )

pl.concat(data).write_parquet('dpr_dashboard/resources/PF2e_martials.parquet')

# Druid comparison
data = []
for p in glob.glob(f"dpr_simulator/resources/Druid_*.parquet"):
    label = Path(p).name.split('.')[0]
    data.append(
        pl
        .scan_parquet(p)
        .head(1_000)
        .with_columns(Label=pl.lit(label))
        .collect()
    )

pl.concat(data).write_parquet('dpr_dashboard/resources/PF2e_druids.parquet')
```

---
