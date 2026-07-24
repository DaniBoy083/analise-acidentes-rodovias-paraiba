from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd


def aggregate_monthly(accidents: pd.DataFrame) -> pd.DataFrame:
    result = accidents.groupby(
        ["mes_numero", "mes_nome"],
        as_index=False,
        observed=True,
    ).agg(
        acidentes=("id", "count"),
        mortos=("mortos", "sum"),
        feridos_graves=("feridos_graves", "sum"),
        feridos_leves=("feridos_leves", "sum"),
        indice_gravidade=("indice_gravidade", "sum"),
        acidentes_fatais=("acidente_fatal", "sum"),
    )
    result["taxa_fatalidade_percentual"] = (
        result["acidentes_fatais"] / result["acidentes"] * 100
    )
    return result.sort_values("mes_numero")


def aggregate_by_dimension(
    accidents: pd.DataFrame,
    dimension: str,
) -> pd.DataFrame:
    result = accidents.groupby(dimension, as_index=False, observed=True).agg(
        acidentes=("id", "count"),
        mortos=("mortos", "sum"),
        feridos_graves=("feridos_graves", "sum"),
        feridos_leves=("feridos_leves", "sum"),
        total_vitimas=("total_vitimas", "sum"),
        indice_gravidade=("indice_gravidade", "sum"),
        acidentes_fatais=("acidente_fatal", "sum"),
    )
    result["taxa_fatalidade_percentual"] = np.where(
        result["acidentes"].gt(0),
        result["acidentes_fatais"] / result["acidentes"] * 100,
        0,
    )
    result["gravidade_media"] = np.where(
        result["acidentes"].gt(0),
        result["indice_gravidade"] / result["acidentes"],
        0,
    )
    return result


def build_kpis(accidents: pd.DataFrame) -> dict[str, Any]:
    return {
        "total_acidentes": int(len(accidents)),
        "total_mortos": int(accidents["mortos"].sum()),
        "total_feridos_graves": int(accidents["feridos_graves"].sum()),
        "total_feridos_leves": int(accidents["feridos_leves"].sum()),
        "total_vitimas": int(accidents["total_vitimas"].sum()),
        "acidentes_fatais": int(accidents["acidente_fatal"].sum()),
        "percentual_acidentes_fatais": round(
            float(accidents["acidente_fatal"].mean() * 100),
            2,
        ),
        "indice_gravidade_total": int(accidents["indice_gravidade"].sum()),
        "indice_gravidade_medio": round(
            float(accidents["indice_gravidade"].mean()),
            2,
        ),
        "municipios_com_acidentes": int(accidents["municipio_norm"].nunique()),
        "rodovias": int(accidents["rodovia"].nunique()),
    }


def build_insights(
    accidents: pd.DataFrame,
    municipality_metrics: pd.DataFrame,
) -> dict[str, Any]:
    monthly = aggregate_monthly(accidents)
    roads = aggregate_by_dimension(accidents, "rodovia").sort_values(
        "acidentes",
        ascending=False,
    )
    causes = aggregate_by_dimension(accidents, "causa_acidente")
    causes_robust = causes.loc[causes["acidentes"].ge(20)].sort_values(
        "gravidade_media",
        ascending=False,
    )

    periods = aggregate_by_dimension(accidents, "turno_binario").set_index(
        "turno_binario"
    )
    weekends = aggregate_by_dimension(accidents, "fim_de_semana").set_index(
        "fim_de_semana"
    )
    tracks = aggregate_by_dimension(accidents, "tipo_pista").set_index("tipo_pista")

    eligible = municipality_metrics.loc[
        municipality_metrics["elegivel_ranking"]
    ].copy()

    correlation = municipality_metrics[
        ["frota_total", "populacao_2025", "acidentes", "mortos"]
    ].corr(numeric_only=True)

    return {
        "mes_com_mais_acidentes": monthly.sort_values(
            "acidentes",
            ascending=False,
        ).iloc[0].to_dict(),
        "rodovia_com_mais_acidentes": roads.iloc[0].to_dict(),
        "causa_maior_gravidade_min_20": causes_robust.iloc[0].to_dict(),
        "comparacao_noite_dia": {
            "dia": periods.loc["Dia"].to_dict(),
            "noite_madrugada": periods.loc["Noite/Madrugada"].to_dict(),
        },
        "comparacao_fim_semana": {
            "dias_uteis": weekends.loc[False].to_dict(),
            "fim_de_semana": weekends.loc[True].to_dict(),
        },
        "comparacao_tipo_pista": {
            str(index): row.to_dict() for index, row in tracks.iterrows()
        },
        "municipio_mais_acidentes": municipality_metrics.sort_values(
            "acidentes",
            ascending=False,
        ).iloc[0].to_dict(),
        "municipio_maior_taxa_frota_min_5": eligible.sort_values(
            "taxa_acidentes_10_mil_veiculos",
            ascending=False,
        ).iloc[0].to_dict(),
        "municipio_maior_taxa_mortes_min_5": eligible.sort_values(
            "taxa_mortes_100_mil_habitantes",
            ascending=False,
        ).iloc[0].to_dict(),
        "correlacao_frota_acidentes": round(
            float(correlation.loc["frota_total", "acidentes"]),
            3,
        ),
        "nota_metodologica": (
            "Taxas municipais são descritivas. O corte mínimo de cinco acidentes "
            "reduz, mas não elimina, a instabilidade de municípios com baixo volume."
        ),
    }
