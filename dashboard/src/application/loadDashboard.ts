import type { DashboardData, DashboardRepository } from "../domain/dashboard.js";

function assertNonEmpty<T>(values: T[], label: string): T[] {
  if (values.length === 0) {
    throw new Error(`A fonte ${label} não retornou registros.`);
  }

  return values;
}

export async function loadDashboard(repository: DashboardRepository): Promise<DashboardData> {
  const [indicators, monthly, roads] = await Promise.all([
    repository.getIndicators(),
    repository.getMonthlyMetrics(),
    repository.getRoadMetrics(),
  ]);

  if (indicators.total_acidentes <= 0) {
    throw new Error("Os indicadores gerais não passaram pela validação mínima.");
  }

  return {
    indicators,
    monthly: assertNonEmpty(monthly, "evolução mensal"),
    roads: assertNonEmpty(roads, "rodovias"),
  };
}
