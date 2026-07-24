import type { DashboardData, DashboardIndicators } from "../domain/dashboard.js";
import { renderMonthlyChart, renderRoadsChart } from "./charts.js";

const integerFormatter = new Intl.NumberFormat("pt-BR", { maximumFractionDigits: 0 });
const decimalFormatter = new Intl.NumberFormat("pt-BR", {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
});

function setText(selector: string, value: string): void {
  document.querySelectorAll<HTMLElement>(selector).forEach((element) => {
    element.textContent = value;
  });
}

function renderIndicators(indicators: DashboardIndicators): void {
  Object.entries(indicators).forEach(([key, value]) => {
    setText(`[data-kpi="${key}"]`, integerFormatter.format(value));
    setText(`[data-kpi-decimal="${key}"]`, decimalFormatter.format(value));
    setText(`[data-kpi-percent="${key}"]`, `${decimalFormatter.format(value)}% do total`);
  });
}

function renderHighlights(data: DashboardData): void {
  const busiestMonth = data.monthly.reduce((current, candidate) =>
    candidate.acidentes > current.acidentes ? candidate : current,
  );
  const busiestRoad = data.roads[0];

  setText(
    '[data-chart-highlight="month"]',
    `${busiestMonth.mes_nome}: ${integerFormatter.format(busiestMonth.acidentes)}`,
  );

  if (busiestRoad) {
    setText(
      '[data-chart-highlight="road"]',
      `${busiestRoad.rodovia}: ${integerFormatter.format(busiestRoad.acidentes)}`,
    );
  }
}

export function renderDashboard(data: DashboardData): void {
  renderIndicators(data.indicators);
  renderHighlights(data);

  const monthlyContainer = document.querySelector<HTMLElement>("[data-monthly-chart]");
  const roadsContainer = document.querySelector<HTMLElement>("[data-roads-chart]");

  if (monthlyContainer) {
    renderMonthlyChart(monthlyContainer, data.monthly);
  }

  if (roadsContainer) {
    renderRoadsChart(roadsContainer, data.roads);
  }
}

export function renderDashboardError(message: string): void {
  document.querySelectorAll<HTMLElement>(".chart-loading").forEach((element) => {
    element.textContent = "Não foi possível carregar os dados.";
  });

  const toast = document.querySelector<HTMLElement>("[data-toast]");
  if (!toast) {
    return;
  }

  toast.textContent = message;
  toast.hidden = false;
  window.setTimeout(() => {
    toast.hidden = true;
  }, 7000);
}
