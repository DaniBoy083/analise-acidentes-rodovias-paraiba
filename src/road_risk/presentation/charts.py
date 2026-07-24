from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from road_risk.application.analysis import aggregate_by_dimension, aggregate_monthly


def _save(figure: plt.Figure, path: Path) -> None:
    figure.tight_layout()
    figure.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(figure)


def create_all_charts(
    accidents: pd.DataFrame,
    municipality_metrics: pd.DataFrame,
    output_directory: Path,
) -> None:
    output_directory.mkdir(parents=True, exist_ok=True)

    monthly = aggregate_monthly(accidents)
    figure, axis = plt.subplots(figsize=(10, 5))
    axis.plot(monthly["mes_nome"], monthly["acidentes"], marker="o")
    axis.set_title("Acidentes por mês - Paraíba, 2025")
    axis.set_xlabel("Mês")
    axis.set_ylabel("Acidentes")
    axis.tick_params(axis="x", rotation=45)
    _save(figure, output_directory / "01_acidentes_por_mes.png")

    roads = aggregate_by_dimension(accidents, "rodovia").nlargest(10, "acidentes")
    figure, axis = plt.subplots(figsize=(10, 5))
    axis.bar(roads["rodovia"], roads["acidentes"])
    axis.set_title("Acidentes por rodovia federal")
    axis.set_xlabel("Rodovia")
    axis.set_ylabel("Acidentes")
    _save(figure, output_directory / "02_acidentes_por_rodovia.png")

    causes = aggregate_by_dimension(accidents, "causa_acidente").nlargest(
        10,
        "acidentes",
    )
    figure, axis = plt.subplots(figsize=(11, 6))
    axis.barh(causes["causa_acidente"][::-1], causes["acidentes"][::-1])
    axis.set_title("Dez causas mais frequentes")
    axis.set_xlabel("Acidentes")
    _save(figure, output_directory / "03_principais_causas.png")

    top_municipalities = municipality_metrics.nlargest(10, "acidentes")
    figure, axis = plt.subplots(figsize=(11, 6))
    axis.barh(
        top_municipalities["municipio"][::-1],
        top_municipalities["acidentes"][::-1],
    )
    axis.set_title("Municípios com mais acidentes")
    axis.set_xlabel("Acidentes")
    _save(figure, output_directory / "04_ranking_municipios_absoluto.png")

    eligible = municipality_metrics.loc[
        municipality_metrics["elegivel_ranking"]
    ].nlargest(10, "taxa_acidentes_10_mil_veiculos")
    figure, axis = plt.subplots(figsize=(11, 6))
    axis.barh(
        eligible["municipio"][::-1],
        eligible["taxa_acidentes_10_mil_veiculos"][::-1],
    )
    axis.set_title("Taxa de acidentes por 10 mil veículos (mínimo de 5 acidentes)")
    axis.set_xlabel("Acidentes por 10 mil veículos")
    _save(figure, output_directory / "05_ranking_municipios_taxa.png")

    day_order = [
        "segunda-feira",
        "terça-feira",
        "quarta-feira",
        "quinta-feira",
        "sexta-feira",
        "sábado",
        "domingo",
    ]
    period_order = ["Madrugada", "Manhã", "Tarde", "Noite"]
    heatmap = pd.crosstab(
        accidents["dia_semana"],
        accidents["faixa_horaria"],
    ).reindex(index=day_order, columns=period_order, fill_value=0)
    figure, axis = plt.subplots(figsize=(8, 6))
    image = axis.imshow(heatmap.values, aspect="auto")
    axis.set_xticks(range(len(period_order)), period_order)
    axis.set_yticks(range(len(day_order)), day_order)
    axis.set_title("Acidentes por dia da semana e faixa horária")
    figure.colorbar(image, ax=axis, label="Acidentes")
    _save(figure, output_directory / "06_mapa_calor_dia_horario.png")

    comparison = aggregate_by_dimension(accidents, "turno_binario")
    figure, axis = plt.subplots(figsize=(7, 5))
    axis.bar(
        comparison["turno_binario"],
        comparison["taxa_fatalidade_percentual"],
    )
    axis.set_title("Percentual de acidentes fatais por período")
    axis.set_ylabel("% de acidentes fatais")
    _save(figure, output_directory / "07_fatalidade_dia_noite.png")

    figure, axis = plt.subplots(figsize=(9, 6))
    axis.scatter(
        municipality_metrics["frota_total"],
        municipality_metrics["acidentes"],
        alpha=0.65,
    )
    axis.set_title("Relação entre frota municipal e acidentes")
    axis.set_xlabel("Frota total")
    axis.set_ylabel("Acidentes")
    _save(figure, output_directory / "08_frota_vs_acidentes.png")
