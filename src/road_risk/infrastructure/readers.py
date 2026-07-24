from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

from road_risk.domain.normalization import normalize_municipality, snake_case
from road_risk.exceptions import DataContractError
from road_risk.infrastructure.security import ensure_file_is_safe

PRF_REQUIRED_COLUMNS = {
    "id",
    "data_inversa",
    "dia_semana",
    "horario",
    "uf",
    "br",
    "km",
    "municipio",
    "causa_acidente",
    "tipo_acidente",
    "fase_dia",
    "condicao_metereologica",
    "tipo_pista",
    "tracado_via",
    "pessoas",
    "mortos",
    "feridos_leves",
    "feridos_graves",
    "veiculos",
    "latitude",
    "longitude",
}

POPULATION_PATTERN = re.compile(
    r"^PB\s+25\s+(\d{5})\s+(.+?)\s+([\d\.]+)\s*$",
    flags=re.MULTILINE,
)


def _validate_columns(
    dataframe: pd.DataFrame,
    required: set[str],
    source_name: str,
) -> None:
    missing = sorted(required.difference(dataframe.columns))
    if missing:
        raise DataContractError(
            f"{source_name}: colunas obrigatórias ausentes: {missing}"
        )


def load_prf_accidents(path: Path, uf: str, year: int) -> pd.DataFrame:
    safe_path = ensure_file_is_safe(path, {".csv"})
    dataframe = pd.read_csv(
        safe_path,
        sep=";",
        encoding="latin1",
        low_memory=False,
    )
    _validate_columns(dataframe, PRF_REQUIRED_COLUMNS, "PRF")
    dataframe = dataframe.loc[dataframe["uf"].eq(uf)].copy()
    parsed_dates = pd.to_datetime(dataframe["data_inversa"], errors="coerce")
    dataframe = dataframe.loc[parsed_dates.dt.year.eq(year)].copy()
    return dataframe


def load_fleet(path: Path, uf: str) -> pd.DataFrame:
    safe_path = ensure_file_is_safe(path, {".xlsx"})
    dataframe = pd.read_excel(
        safe_path,
        sheet_name=0,
        header=3,
        engine="openpyxl",
    )
    dataframe.columns = [snake_case(column) for column in dataframe.columns]
    required = {"uf", "municipio", "total", "motocicleta", "motoneta"}
    _validate_columns(dataframe, required, "SENATRAN")

    dataframe = dataframe.loc[dataframe["uf"].eq(uf)].copy()
    dataframe = dataframe.rename(
        columns={
            "municipio": "municipio_frota",
            "total": "frota_total",
        }
    )
    dataframe["municipio_norm"] = dataframe["municipio_frota"].map(
        normalize_municipality
    )

    excluded = {"uf", "municipio_frota", "municipio_norm"}
    for column in dataframe.columns.difference(list(excluded)):
        dataframe[column] = (
            pd.to_numeric(dataframe[column], errors="coerce")
            .fillna(0)
            .astype(int)
        )
    return dataframe


def load_population(path: Path, uf: str) -> pd.DataFrame:
    if uf != "PB":
        raise DataContractError(
            "O parser incluído foi validado para a seção da Paraíba no PDF de 2025."
        )

    safe_path = ensure_file_is_safe(path, {".pdf"})
    reader = PdfReader(str(safe_path))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    matches = POPULATION_PATTERN.findall(text)
    if len(matches) != 223:
        raise DataContractError(
            f"IBGE: eram esperados 223 municípios da Paraíba; encontrados {len(matches)}."
        )

    rows = []
    for code_5, municipality, population in matches:
        rows.append(
            {
                "uf": uf,
                "codigo_uf": 25,
                "codigo_municipio_5": code_5,
                "codigo_ibge": int(f"25{code_5}"),
                "municipio": municipality.strip(),
                "populacao_2025": int(population.replace(".", "")),
                "municipio_norm": normalize_municipality(municipality),
            }
        )
    return pd.DataFrame(rows)
