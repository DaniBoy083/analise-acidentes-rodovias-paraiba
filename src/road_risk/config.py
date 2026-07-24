from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class AnalysisConfig:
    uf: str = "PB"
    year: int = 2025
    minimum_accidents_for_rate_ranking: int = 5
    death_weight: int = 5
    serious_injury_weight: int = 3
    minor_injury_weight: int = 1


@dataclass(frozen=True, slots=True)
class ProjectPaths:
    root: Path
    raw: Path
    interim: Path
    processed: Path
    dashboard: Path
    figures: Path
    reports: Path

    @classmethod
    def from_root(cls, root: Path) -> "ProjectPaths":
        root = root.resolve()
        return cls(
            root=root,
            raw=root / "data" / "raw",
            interim=root / "data" / "interim",
            processed=root / "data" / "processed",
            dashboard=root / "data" / "dashboard",
            figures=root / "reports" / "figures",
            reports=root / "reports",
        )

    def ensure_output_directories(self) -> None:
        for path in (
            self.interim,
            self.processed,
            self.dashboard,
            self.figures,
            self.reports,
        ):
            path.mkdir(parents=True, exist_ok=True)
