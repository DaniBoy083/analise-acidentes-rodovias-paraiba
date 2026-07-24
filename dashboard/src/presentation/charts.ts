import type { MonthlyMetric, RoadMetric } from "../domain/dashboard.js";

const SVG_NAMESPACE = "http://www.w3.org/2000/svg";

function createSvgElement<K extends keyof SVGElementTagNameMap>(
  name: K,
  attributes: Record<string, string>,
): SVGElementTagNameMap[K] {
  const element = document.createElementNS(SVG_NAMESPACE, name);
  Object.entries(attributes).forEach(([attribute, value]) => element.setAttribute(attribute, value));
  return element;
}

function appendText(
  parent: SVGElement,
  content: string,
  x: number,
  y: number,
  className: string,
  anchor: "start" | "middle" | "end" = "start",
): void {
  const text = createSvgElement("text", {
    x: String(x),
    y: String(y),
    class: className,
    "text-anchor": anchor,
  });
  text.textContent = content;
  parent.append(text);
}

export function renderMonthlyChart(container: HTMLElement, metrics: MonthlyMetric[]): void {
  const width = 760;
  const height = 330;
  const padding = { top: 26, right: 22, bottom: 52, left: 48 };
  const chartWidth = width - padding.left - padding.right;
  const chartHeight = height - padding.top - padding.bottom;
  const maximum = Math.max(...metrics.map((metric) => metric.acidentes));
  const minimum = Math.min(...metrics.map((metric) => metric.acidentes));
  const range = Math.max(maximum - minimum, 1);

  const points = metrics.map((metric, index) => {
    const x = padding.left + (index / Math.max(metrics.length - 1, 1)) * chartWidth;
    const normalized = (metric.acidentes - minimum) / range;
    const y = padding.top + chartHeight - normalized * (chartHeight * 0.82) - chartHeight * 0.08;
    return { x, y, metric };
  });

  const svg = createSvgElement("svg", {
    viewBox: `0 0 ${width} ${height}`,
    role: "img",
    "aria-label": "Evolução mensal de acidentes em 2025",
  });

  const defs = createSvgElement("defs", {});
  const gradient = createSvgElement("linearGradient", {
    id: "monthly-gradient",
    x1: "0",
    y1: "0",
    x2: "0",
    y2: "1",
  });
  gradient.append(
    createSvgElement("stop", { offset: "0%", "stop-color": "#d71920", "stop-opacity": "0.38" }),
    createSvgElement("stop", { offset: "100%", "stop-color": "#d71920", "stop-opacity": "0" }),
  );
  defs.append(gradient);
  svg.append(defs);

  for (let index = 0; index <= 4; index += 1) {
    const y = padding.top + (index / 4) * chartHeight;
    svg.append(
      createSvgElement("line", {
        x1: String(padding.left),
        y1: String(y),
        x2: String(width - padding.right),
        y2: String(y),
        class: "chart-grid-line",
      }),
    );
  }

  const firstPoint = points[0];
  const lastPoint = points.at(-1);

  if (!firstPoint || !lastPoint) {
    container.textContent = "Não há dados suficientes para gerar o gráfico.";
    return;
  }

  const areaPath = [
    `M ${firstPoint.x} ${padding.top + chartHeight}`,
    ...points.map((point) => `L ${point.x} ${point.y}`),
    `L ${lastPoint.x} ${padding.top + chartHeight}`,
    "Z",
  ].join(" ");

  const linePath = points
    .map((point, index) => `${index === 0 ? "M" : "L"} ${point.x} ${point.y}`)
    .join(" ");

  svg.append(
    createSvgElement("path", { d: areaPath, fill: "url(#monthly-gradient)" }),
    createSvgElement("path", { d: linePath, class: "chart-line" }),
  );

  points.forEach(({ x, y, metric }, index) => {
    const group = createSvgElement("g", { class: "chart-point-group" });
    const title = createSvgElement("title", {});
    title.textContent = `${metric.mes_nome}: ${metric.acidentes.toLocaleString("pt-BR")} acidentes`;

    group.append(
      title,
      createSvgElement("circle", { cx: String(x), cy: String(y), r: "6", class: "chart-point" }),
    );

    if (index % 2 === 0 || metrics.length <= 8) {
      appendText(group, metric.mes_nome.slice(0, 3), x, height - 19, "chart-axis-label", "middle");
    }

    svg.append(group);
  });

  appendText(svg, maximum.toLocaleString("pt-BR"), padding.left - 10, padding.top + 4, "chart-axis-label", "end");
  appendText(svg, minimum.toLocaleString("pt-BR"), padding.left - 10, padding.top + chartHeight, "chart-axis-label", "end");

  container.replaceChildren(svg);
}

export function renderRoadsChart(container: HTMLElement, roads: RoadMetric[]): void {
  const topRoads = roads.slice(0, 5);
  const width = 760;
  const rowHeight = 52;
  const height = topRoads.length * rowHeight + 34;
  const labelWidth = 82;
  const valueWidth = 58;
  const maximum = Math.max(...topRoads.map((road) => road.acidentes));
  const usableWidth = width - labelWidth - valueWidth - 18;

  const svg = createSvgElement("svg", {
    viewBox: `0 0 ${width} ${height}`,
    role: "img",
    "aria-label": "Ranking das cinco rodovias com mais acidentes",
  });

  topRoads.forEach((road, index) => {
    const y = index * rowHeight + 14;
    const barWidth = (road.acidentes / maximum) * usableWidth;
    const group = createSvgElement("g", { class: "road-bar-group" });
    const title = createSvgElement("title", {});
    title.textContent = `${road.rodovia}: ${road.acidentes.toLocaleString("pt-BR")} acidentes`;

    group.append(
      title,
      createSvgElement("rect", {
        x: String(labelWidth),
        y: String(y),
        width: String(usableWidth),
        height: "22",
        rx: "4",
        class: "road-bar-track",
      }),
      createSvgElement("rect", {
        x: String(labelWidth),
        y: String(y),
        width: String(barWidth),
        height: "22",
        rx: "4",
        class: "road-bar-value",
      }),
    );

    appendText(group, road.rodovia, labelWidth - 12, y + 16, "road-label", "end");
    appendText(
      group,
      road.acidentes.toLocaleString("pt-BR"),
      labelWidth + usableWidth + 12,
      y + 16,
      "road-value",
      "start",
    );

    svg.append(group);
  });

  container.replaceChildren(svg);
}
