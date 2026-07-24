from __future__ import annotations

import logging

import pandas as pd

from road_risk.application.analysis import (
    aggregate_by_dimension,
    aggregate_monthly,
    build_insights,
    build_kpis,
)
from road_risk.application.quality import build_quality_report
from road_risk.config import AnalysisConfig, ProjectPaths
from road_risk.domain.features import add_accident_features
from road_risk.domain.metrics import build_municipality_metrics
from road_risk.infrastructure.readers import (
    load_fleet,
    load_population,
    load_prf_accidents,
)
from road_risk.infrastructure.writers import write_csv_atomic, write_json_atomic
from road_risk.presentation.charts import create_all_charts
from road_risk.presentation.dashboard import build_dashboard_html

LOGGER = logging.getLogger(__name__)


def run_pipeline(
    paths: ProjectPaths,
    config: AnalysisConfig,
    create_charts: bool = True,
) -> None:
    paths.ensure_output_directories()

    prf_path = paths.raw / "datatran2025.csv"
    fleet_path = paths.raw / "frota_municipio_dez_2025.xlsx"
    population_path = paths.raw / "populacao_2025.pdf"

    LOGGER.info("Carregando fontes de dados.")
    raw_accidents = load_prf_accidents(prf_path, config.uf, config.year)
    population = load_population(population_path, config.uf)
    fleet = load_fleet(fleet_path, config.uf)

    LOGGER.info("Criando variáveis derivadas.")
    accidents = add_accident_features(raw_accidents, config)
    municipality_metrics = build_municipality_metrics(
        accidents,
        population,
        fleet,
        config,
    )

    accidents = (
        accidents.merge(
            population[
                ["codigo_ibge", "municipio_norm", "populacao_2025"]
            ],
            on="municipio_norm",
            how="left",
            validate="many_to_one",
        )
        .merge(
            fleet[
                [
                    "municipio_norm",
                    "frota_total",
                    "motocicleta",
                    "motoneta",
                ]
            ],
            on="municipio_norm",
            how="left",
            validate="many_to_one",
        )
    )
    rates = municipality_metrics.set_index("municipio_norm")
    accidents["taxa_municipal_acidentes_10_mil_veiculos"] = accidents[
        "municipio_norm"
    ].map(rates["taxa_acidentes_10_mil_veiculos"])
    accidents["taxa_municipal_mortes_100_mil_habitantes"] = accidents[
        "municipio_norm"
    ].map(rates["taxa_mortes_100_mil_habitantes"])

    LOGGER.info("Exportando bases intermediárias e processadas.")
    write_csv_atomic(
        accidents,
        paths.interim / "acidentes_pb_tratados.csv",
        paths.root,
    )
    write_csv_atomic(
        fleet,
        paths.interim / "frota_pb_tratada.csv",
        paths.root,
    )
    write_csv_atomic(
        population,
        paths.interim / "populacao_pb_2025.csv",
        paths.root,
    )
    write_csv_atomic(
        accidents,
        paths.processed / "base_analitica_acidentes.csv",
        paths.root,
    )
    write_csv_atomic(
        municipality_metrics,
        paths.processed / "indicadores_municipais.csv",
        paths.root,
    )

    dashboard_tables: dict[str, pd.DataFrame] = {
        "evolucao_mensal": aggregate_monthly(accidents),
        "rodovias": aggregate_by_dimension(accidents, "rodovia").sort_values(
            "acidentes",
            ascending=False,
        ),
        "causas": aggregate_by_dimension(accidents, "causa_acidente").sort_values(
            "acidentes",
            ascending=False,
        ),
        "tipos_acidente": aggregate_by_dimension(
            accidents,
            "tipo_acidente",
        ).sort_values("acidentes", ascending=False),
        "condicoes_tempo": aggregate_by_dimension(
            accidents,
            "condicao_metereologica",
        ).sort_values("acidentes", ascending=False),
        "tipos_pista": aggregate_by_dimension(
            accidents,
            "tipo_pista",
        ).sort_values("acidentes", ascending=False),
        "faixas_horarias": aggregate_by_dimension(
            accidents,
            "faixa_horaria",
        ).sort_values("acidentes", ascending=False),
        "municipios": municipality_metrics.sort_values(
            "acidentes",
            ascending=False,
        ),
        "mapa_acidentes": accidents[
            [
                "id",
                "data_inversa",
                "municipio",
                "rodovia",
                "km",
                "latitude",
                "longitude",
                "causa_acidente",
                "tipo_acidente",
                "mortos",
                "feridos_graves",
                "feridos_leves",
                "indice_gravidade",
                "acidente_fatal",
            ]
        ],
    }
    for name, dataframe in dashboard_tables.items():
        write_csv_atomic(
            dataframe,
            paths.dashboard / f"{name}.csv",
            paths.root,
        )

    heatmap = pd.crosstab(
        accidents["dia_semana"],
        accidents["faixa_horaria"],
    ).reset_index()
    write_csv_atomic(
        heatmap,
        paths.dashboard / "dia_semana_faixa_horaria.csv",
        paths.root,
    )

    quality = build_quality_report(
        raw_accidents,
        accidents,
        population,
        fleet,
    )
    insights = build_insights(accidents, municipality_metrics)
    write_json_atomic(
        quality,
        paths.reports / "data_quality_report.json",
        paths.root,
    )
    write_json_atomic(
        build_kpis(accidents),
        paths.dashboard / "indicadores_gerais.json",
        paths.root,
    )
    write_json_atomic(
        insights,
        paths.reports / "insights.json",
        paths.root,
    )

    LOGGER.info("Gerando dashboard HTML.")
    build_dashboard_html(
        accidents,
        paths.reports / "dashboard_interativo.html",
    )

    if create_charts:
        LOGGER.info("Gerando figuras.")
        create_all_charts(accidents, municipality_metrics, paths.figures)

    LOGGER.info("Pipeline concluído.")
