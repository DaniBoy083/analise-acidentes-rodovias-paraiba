from __future__ import annotations

from typing import Any

import pandas as pd


def build_quality_report(
    raw_accidents: pd.DataFrame,
    accidents: pd.DataFrame,
    population: pd.DataFrame,
    fleet: pd.DataFrame,
) -> dict[str, Any]:
    accident_municipalities = set(accidents["municipio_norm"])
    population_municipalities = set(population["municipio_norm"])
    fleet_municipalities = set(fleet["municipio_norm"])

    return {
        "raw_accident_rows_pb": int(len(raw_accidents)),
        "processed_accident_rows_pb": int(len(accidents)),
        "unique_accident_ids": int(accidents["id"].nunique()),
        "duplicate_accident_ids": int(accidents["id"].duplicated().sum()),
        "population_rows": int(len(population)),
        "fleet_rows": int(len(fleet)),
        "accident_municipalities": int(len(accident_municipalities)),
        "join_coverage_population_percent": round(
            100
            * len(accident_municipalities & population_municipalities)
            / max(len(accident_municipalities), 1),
            2,
        ),
        "join_coverage_fleet_percent": round(
            100
            * len(accident_municipalities & fleet_municipalities)
            / max(len(accident_municipalities), 1),
            2,
        ),
        "unmatched_population": sorted(
            accident_municipalities - population_municipalities
        ),
        "unmatched_fleet": sorted(accident_municipalities - fleet_municipalities),
        "missing_values_processed": {
            column: int(value)
            for column, value in accidents.isna().sum().items()
            if int(value) > 0
        },
    }
