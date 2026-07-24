from __future__ import annotations

import argparse
import logging
from pathlib import Path

from road_risk.application.pipeline import run_pipeline
from road_risk.config import AnalysisConfig, ProjectPaths


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Executa a análise de acidentes rodoviários da Paraíba."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="Raiz do projeto.",
    )
    parser.add_argument(
        "--skip-charts",
        action="store_true",
        help="Não gerar imagens estáticas.",
    )
    return parser


def main() -> None:
    arguments = build_parser().parse_args()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    paths = ProjectPaths.from_root(arguments.root)
    run_pipeline(
        paths=paths,
        config=AnalysisConfig(),
        create_charts=not arguments.skip_charts,
    )


if __name__ == "__main__":
    main()
