from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

from road_risk.infrastructure.security import ensure_within_root


def write_csv_atomic(
    dataframe: pd.DataFrame,
    path: Path,
    allowed_root: Path,
) -> None:
    target = ensure_within_root(path, allowed_root)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(target.suffix + ".tmp")
    dataframe.to_csv(temporary, index=False, encoding="utf-8-sig")
    temporary.replace(target)


def write_json_atomic(
    payload: dict[str, Any] | list[Any],
    path: Path,
    allowed_root: Path,
) -> None:
    target = ensure_within_root(path, allowed_root)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(target.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, default=str),
        encoding="utf-8",
    )
    temporary.replace(target)
