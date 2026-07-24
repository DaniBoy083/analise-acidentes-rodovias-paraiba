import type {
  DashboardIndicators,
  DashboardRepository,
  MonthlyMetric,
  RoadMetric,
} from "../domain/dashboard.js";
import { parseCsv, toNumber } from "./csv.js";

async function fetchResource(path: string): Promise<Response> {
  const response = await fetch(path, {
    headers: { Accept: "application/json, text/csv;q=0.9, text/plain;q=0.8" },
    credentials: "same-origin",
  });

  if (!response.ok) {
    throw new Error(`Falha ao carregar ${path}: HTTP ${response.status}`);
  }

  return response;
}

export class HttpDashboardRepository implements DashboardRepository {
  async getIndicators(): Promise<DashboardIndicators> {
    const response = await fetchResource("/data/indicadores_gerais.json");
    return (await response.json()) as DashboardIndicators;
  }

  async getMonthlyMetrics(): Promise<MonthlyMetric[]> {
    const response = await fetchResource("/data/evolucao_mensal.csv");
    const rows = parseCsv(await response.text());

    return rows
      .map<MonthlyMetric>((row) => ({
        mes_numero: toNumber(row.mes_numero),
        mes_nome: row.mes_nome ?? "Não informado",
        acidentes: toNumber(row.acidentes),
        mortos: toNumber(row.mortos),
        feridos_graves: toNumber(row.feridos_graves),
        feridos_leves: toNumber(row.feridos_leves),
        indice_gravidade: toNumber(row.indice_gravidade),
        acidentes_fatais: toNumber(row.acidentes_fatais),
        taxa_fatalidade_percentual: toNumber(row.taxa_fatalidade_percentual),
      }))
      .sort((first, second) => first.mes_numero - second.mes_numero);
  }

  async getRoadMetrics(): Promise<RoadMetric[]> {
    const response = await fetchResource("/data/rodovias.csv");
    const rows = parseCsv(await response.text());

    return rows
      .map<RoadMetric>((row) => ({
        rodovia: row.rodovia ?? "Não informado",
        acidentes: toNumber(row.acidentes),
        mortos: toNumber(row.mortos),
        feridos_graves: toNumber(row.feridos_graves),
        feridos_leves: toNumber(row.feridos_leves),
        total_vitimas: toNumber(row.total_vitimas),
        indice_gravidade: toNumber(row.indice_gravidade),
        acidentes_fatais: toNumber(row.acidentes_fatais),
        taxa_fatalidade_percentual: toNumber(row.taxa_fatalidade_percentual),
        gravidade_media: toNumber(row.gravidade_media),
      }))
      .sort((first, second) => second.acidentes - first.acidentes);
  }
}
