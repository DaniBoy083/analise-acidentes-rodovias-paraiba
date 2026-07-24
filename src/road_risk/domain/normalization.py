from __future__ import annotations

import re
import unicodedata
from typing import Final

import pandas as pd

MUNICIPALITY_ALIASES: Final[dict[str, str]] = {
    "SANTAREM": "JOCA CLAUDINO",
    "SAO DOMINGOS DE POMBAL": "SAO DOMINGOS",
    "OLHO DAGUA": "OLHO D AGUA",
}


def normalize_text(value: object) -> str:
    """Normaliza texto para chaves técnicas estáveis e sem acentos."""
    if value is None or pd.isna(value):
        return ""

    text = str(value).strip().upper()
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^A-Z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def normalize_municipality(value: object) -> str:
    normalized = normalize_text(value)
    return MUNICIPALITY_ALIASES.get(normalized, normalized)


def snake_case(value: object) -> str:
    return normalize_text(value).lower().replace(" ", "_")
