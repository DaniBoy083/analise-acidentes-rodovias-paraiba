from __future__ import annotations

import numpy as np
import pandas as pd

from road_risk.config import AnalysisConfig
from road_risk.domain.normalization import normalize_municipality, normalize_text

MONTH_NAMES = {
    1: "Janeiro",
    2: "Fevereiro",
    3: "Março",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro",
}


def add_accident_features(
    accidents: pd.DataFrame,
    config: AnalysisConfig,
) -> pd.DataFrame:
    """Adiciona variáveis derivadas sem modificar o DataFrame de entrada."""
    result = accidents.copy()

    for column in ("km", "latitude", "longitude"):
        result[column] = pd.to_numeric(
            result[column].astype(str).str.replace(",", ".", regex=False),
            errors="coerce",
        )

    result["data"] = pd.to_datetime(result["data_inversa"], errors="coerce")
    result["hora"] = pd.to_datetime(
        result["horario"],
        format="%H:%M:%S",
        errors="coerce",
    ).dt.hour
    result["data_hora"] = pd.to_datetime(
        result["data_inversa"].astype(str) + " " + result["horario"].astype(str),
        errors="coerce",
    )

    result["ano"] = result["data"].dt.year
    result["mes_numero"] = result["data"].dt.month
    result["mes_nome"] = result["mes_numero"].map(MONTH_NAMES)
    result["trimestre"] = "T" + result["data"].dt.quarter.astype("Int64").astype(str)
    result["dia_mes"] = result["data"].dt.day
    result["dia_semana_norm"] = result["dia_semana"].map(normalize_text)
    result["fim_de_semana"] = result["dia_semana_norm"].isin({"SABADO", "DOMINGO"})

    result["faixa_horaria"] = pd.cut(
        result["hora"],
        bins=[-1, 5, 11, 17, 23],
        labels=["Madrugada", "Manhã", "Tarde", "Noite"],
    ).astype(str)
    result["turno_binario"] = np.where(
        result["hora"].between(18, 23) | result["hora"].between(0, 5),
        "Noite/Madrugada",
        "Dia",
    )

    result["total_vitimas"] = result[
        ["mortos", "feridos_graves", "feridos_leves"]
    ].sum(axis=1)
    result["acidente_fatal"] = result["mortos"].gt(0)
    result["acidente_com_vitimas"] = result["total_vitimas"].gt(0)
    result["indice_gravidade"] = (
        result["mortos"] * config.death_weight
        + result["feridos_graves"] * config.serious_injury_weight
        + result["feridos_leves"] * config.minor_injury_weight
    )
    result["taxa_fatalidade_acidente"] = np.where(
        result["pessoas"].gt(0),
        result["mortos"] / result["pessoas"] * 100,
        np.nan,
    )

    result["municipio_norm"] = result["municipio"].map(normalize_municipality)
    result["condicao_metereologica"] = result["condicao_metereologica"].fillna(
        "Não informado"
    )
    clear_weather = result["condicao_metereologica"].map(normalize_text).isin(
        {"CEU CLARO", "SOL"}
    )
    result["condicao_tempo_grupo"] = np.where(
        clear_weather,
        "Tempo claro/sol",
        "Condição adversa/outros",
    )

    route = result["tracado_via"].fillna("")
    result["tracado_categoria"] = np.select(
        [
            route.str.contains("Curva", case=False),
            route.str.contains("Reta", case=False),
        ],
        ["Curva", "Reta"],
        default="Outros/Não informado",
    )

    result["classificacao_padronizada"] = np.select(
        [
            result["mortos"].gt(0),
            result[["feridos_graves", "feridos_leves"]].sum(axis=1).gt(0),
        ],
        ["Com Vítimas Fatais", "Com Vítimas Feridas"],
        default="Sem Vítimas",
    )
    result["rodovia"] = result["br"].map(
        lambda value: f"BR-{int(value)}" if pd.notna(value) else "Não informado"
    )
    return result
