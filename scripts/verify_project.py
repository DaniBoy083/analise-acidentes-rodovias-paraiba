from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    accidents = pd.read_csv(
        root / "data" / "processed" / "base_analitica_acidentes.csv",
        encoding="utf-8-sig",
    )
    municipalities = pd.read_csv(
        root / "data" / "processed" / "indicadores_municipais.csv",
        encoding="utf-8-sig",
    )
    quality = json.loads(
        (root / "reports" / "data_quality_report.json").read_text(
            encoding="utf-8"
        )
    )

    assert len(accidents) == 1978
    assert accidents["id"].nunique() == 1978
    assert len(municipalities) == 223
    assert accidents["codigo_ibge"].isna().sum() == 0
    assert accidents["frota_total"].isna().sum() == 0
    assert quality["join_coverage_population_percent"] == 100.0
    assert quality["join_coverage_fleet_percent"] == 100.0
    print("Verificação concluída: artefatos consistentes.")


if __name__ == "__main__":
    main()
