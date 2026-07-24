from __future__ import annotations

import hashlib
from pathlib import Path

from road_risk.exceptions import UnsafePathError

MAX_INPUT_SIZE_BYTES = 150 * 1024 * 1024


def ensure_file_is_safe(path: Path, allowed_suffixes: set[str]) -> Path:
    resolved = path.resolve()
    if not resolved.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {resolved}")
    if resolved.suffix.lower() not in allowed_suffixes:
        raise ValueError(f"Extensão não permitida: {resolved.suffix}")
    if resolved.stat().st_size > MAX_INPUT_SIZE_BYTES:
        raise ValueError(f"Arquivo excede o limite de segurança: {resolved}")
    return resolved


def ensure_within_root(path: Path, root: Path) -> Path:
    resolved_path = path.resolve()
    resolved_root = root.resolve()
    if resolved_path != resolved_root and resolved_root not in resolved_path.parents:
        raise UnsafePathError(f"Caminho fora da raiz autorizada: {resolved_path}")
    return resolved_path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
