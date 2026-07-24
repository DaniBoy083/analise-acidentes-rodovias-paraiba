from __future__ import annotations

import numpy as np
import pandas as pd

from road_risk.config import AnalysisConfig


ACCIDENT_METRIC_COLUMNS = (
    "acidentes",
    "acidentes_fatais",
    "mortos",
    "feridos_graves",
    "feridos_leves",
    "total_vitimas",
    "pessoas",
    "veiculos_envolvidos",
    "indice_gravidade",
)


def build_municipality_metrics(
    accidents: pd.DataFrame,
    population: pd.DataFrame,
    fleet: pd.DataFrame,
    config: AnalysisConfig,
) -> pd.DataFrame:
    aggregated = accidents.groupby("municipio_norm", as_index=False).agg(
        acidentes=("id", "count"),
        acidentes_fatais=("acidente_fatal", "sum"),
        mortos=("mortos", "sum"),
        feridos_graves=("feridos_graves", "sum"),
        feridos_leves=("feridos_leves", "sum"),
        total_vitimas=("total_vitimas", "sum"),
        pessoas=("pessoas", "sum"),
        veiculos_envolvidos=("veiculos", "sum"),
        indice_gravidade=("indice_gravidade", "sum"),
    )

    metrics = (
        population.merge(
            fleet,
            on=["uf", "municipio_norm"],
            how="left",
            suffixes=("_populacao", "_frota"),
            validate="one_to_one",
        )
        .merge(
            aggregated,
            on="municipio_norm",
            how="left",
            validate="one_to_one",
        )
    )

    for column in ACCIDENT_METRIC_COLUMNS:
        metrics[column] = metrics[column].fillna(0).astype(int)

    metrics["taxa_acidentes_10_mil_veiculos"] = safe_rate(
        metrics["acidentes"],
        metrics["frota_total"],
        10_000,
    )
    metrics["taxa_mortes_100_mil_habitantes"] = safe_rate(
        metrics["mortos"],
        metrics["populacao_2025"],
        100_000,
    )
    metrics["taxa_acidentes_100_mil_habitantes"] = safe_rate(
        metrics["acidentes"],
        metrics["populacao_2025"],
        100_000,
    )
    metrics["taxa_fatalidade_percentual"] = safe_rate(
        metrics["acidentes_fatais"],
        metrics["acidentes"],
        100,
    )
    metrics["motocicletas_percentual_frota"] = safe_rate(
        metrics["motocicleta"] + metrics["motoneta"],
        metrics["frota_total"],
        100,
    )
    metrics["elegivel_ranking"] = (
        metrics["acidentes"] >= config.minimum_accidents_for_rate_ranking
    )
    return metrics


def safe_rate(
    numerator: pd.Series,
    denominator: pd.Series,
    multiplier: float,
) -> pd.Series:
    denominator = denominator.replace(0, np.nan)
    result = numerator / denominator * multiplier
    return result.fillna(0.0)
