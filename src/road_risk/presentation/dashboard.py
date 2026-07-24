from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from plotly.offline import get_plotlyjs


def build_dashboard_html(accidents: pd.DataFrame, output_path: Path) -> None:
    columns = [
        "id",
        "data_inversa",
        "mes_numero",
        "mes_nome",
        "dia_semana",
        "faixa_horaria",
        "municipio",
        "rodovia",
        "causa_acidente",
        "tipo_acidente",
        "tipo_pista",
        "fase_dia",
        "condicao_metereologica",
        "mortos",
        "feridos_graves",
        "feridos_leves",
        "total_vitimas",
        "indice_gravidade",
        "acidente_fatal",
        "latitude",
        "longitude",
    ]
    records = accidents[columns].copy()
    records["acidente_fatal"] = records["acidente_fatal"].astype(bool)
    data_json = records.where(pd.notna(records), None).to_dict(orient="records")

    plotly_js = get_plotlyjs()
    template = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mapa de Risco Rodoviário da Paraíba</title>
<style>
:root {
  color-scheme: light;
  --surface: #ffffff;
  --background: #f4f6f8;
  --text: #17202a;
  --muted: #5d6d7e;
  --border: #dfe6e9;
}
* { box-sizing: border-box; }
body { margin: 0; font-family: Inter, system-ui, sans-serif; background: var(--background); color: var(--text); }
header { padding: 28px clamp(18px, 5vw, 64px); background: var(--surface); border-bottom: 1px solid var(--border); }
header h1 { margin: 0 0 8px; font-size: clamp(24px, 4vw, 38px); }
header p { margin: 0; color: var(--muted); }
main { padding: 22px clamp(14px, 4vw, 56px) 50px; }
.filters, .cards, .grid { display: grid; gap: 14px; }
.filters { grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); margin-bottom: 16px; }
.filter, .card, .panel { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; }
.filter { padding: 12px; }
.filter label { display: block; font-size: 12px; color: var(--muted); margin-bottom: 6px; }
.filter select { width: 100%; padding: 9px; border: 1px solid var(--border); border-radius: 8px; background: white; }
.cards { grid-template-columns: repeat(auto-fit, minmax(145px, 1fr)); margin-bottom: 16px; }
.card { padding: 16px; }
.card span { display: block; color: var(--muted); font-size: 12px; }
.card strong { display: block; margin-top: 6px; font-size: 25px; }
.grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.panel { padding: 8px; min-height: 390px; }
.panel.full { grid-column: 1 / -1; }
.note { margin-top: 16px; color: var(--muted); font-size: 13px; }
@media (max-width: 900px) { .grid { grid-template-columns: 1fr; } .panel.full { grid-column: auto; } }
</style>
<script>__PLOTLY__</script>
</head>
<body>
<header>
  <h1>Mapa de Risco Rodoviário da Paraíba</h1>
  <p>Acidentes em rodovias federais - 2025. Use os filtros para explorar os registros.</p>
</header>
<main>
  <section class="filters">
    <div class="filter"><label for="municipio">Município</label><select id="municipio"></select></div>
    <div class="filter"><label for="rodovia">Rodovia</label><select id="rodovia"></select></div>
    <div class="filter"><label for="mes">Mês</label><select id="mes"></select></div>
    <div class="filter"><label for="fatal">Classificação</label><select id="fatal">
      <option value="">Todos</option><option value="true">Com morte</option><option value="false">Sem morte</option>
    </select></div>
  </section>

  <section class="cards">
    <div class="card"><span>Acidentes</span><strong id="kpi-acidentes">0</strong></div>
    <div class="card"><span>Mortos</span><strong id="kpi-mortos">0</strong></div>
    <div class="card"><span>Feridos graves</span><strong id="kpi-graves">0</strong></div>
    <div class="card"><span>Total de vítimas</span><strong id="kpi-vitimas">0</strong></div>
    <div class="card"><span>Acidentes fatais</span><strong id="kpi-fatais">0</strong></div>
    <div class="card"><span>Gravidade média</span><strong id="kpi-gravidade">0</strong></div>
  </section>

  <section class="grid">
    <div class="panel" id="chart-month"></div>
    <div class="panel" id="chart-road"></div>
    <div class="panel" id="chart-cause"></div>
    <div class="panel" id="chart-period"></div>
    <div class="panel full" id="chart-map"></div>
  </section>
  <p class="note">O índice de gravidade é exploratório: mortos × 5 + feridos graves × 3 + feridos leves. Não representa indicador oficial da PRF.</p>
</main>
<script>
const DATA = __DATA__;
const monthOrder = ["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"];

function uniqueSorted(field) {
  return [...new Set(DATA.map(d => d[field]).filter(v => v !== null && v !== ""))].sort((a,b) => String(a).localeCompare(String(b), "pt-BR"));
}
function fillSelect(id, values, allLabel="Todos") {
  const select = document.getElementById(id);
  select.innerHTML = `<option value="">${allLabel}</option>` + values.map(v => `<option value="${String(v).replaceAll('"','&quot;')}">${v}</option>`).join("");
}
fillSelect("municipio", uniqueSorted("municipio"));
fillSelect("rodovia", uniqueSorted("rodovia"));
fillSelect("mes", monthOrder.filter(m => DATA.some(d => d.mes_nome === m)));

function filteredData() {
  const municipality = document.getElementById("municipio").value;
  const road = document.getElementById("rodovia").value;
  const month = document.getElementById("mes").value;
  const fatal = document.getElementById("fatal").value;
  return DATA.filter(d =>
    (!municipality || d.municipio === municipality) &&
    (!road || d.rodovia === road) &&
    (!month || d.mes_nome === month) &&
    (!fatal || String(d.acidente_fatal) === fatal)
  );
}
function aggregate(rows, field) {
  const map = new Map();
  for (const row of rows) map.set(row[field], (map.get(row[field]) || 0) + 1);
  return [...map.entries()].sort((a,b) => b[1] - a[1]);
}
function sum(rows, field) { return rows.reduce((total, row) => total + (Number(row[field]) || 0), 0); }
function formatNumber(value, decimals=0) { return Number(value).toLocaleString("pt-BR", {minimumFractionDigits: decimals, maximumFractionDigits: decimals}); }

function update() {
  const rows = filteredData();
  document.getElementById("kpi-acidentes").textContent = formatNumber(rows.length);
  document.getElementById("kpi-mortos").textContent = formatNumber(sum(rows, "mortos"));
  document.getElementById("kpi-graves").textContent = formatNumber(sum(rows, "feridos_graves"));
  document.getElementById("kpi-vitimas").textContent = formatNumber(sum(rows, "total_vitimas"));
  document.getElementById("kpi-fatais").textContent = formatNumber(rows.filter(d => d.acidente_fatal).length);
  document.getElementById("kpi-gravidade").textContent = formatNumber(rows.length ? sum(rows, "indice_gravidade") / rows.length : 0, 2);

  const monthAgg = aggregate(rows, "mes_nome");
  const monthMap = Object.fromEntries(monthAgg);
  Plotly.react("chart-month", [{
    x: monthOrder,
    y: monthOrder.map(m => monthMap[m] || 0),
    type: "scatter",
    mode: "lines+markers",
    hovertemplate: "%{x}: %{y} acidentes<extra></extra>"
  }], {title:"Evolução mensal", margin:{t:55,r:25,b:55,l:55}}, {responsive:true, displaylogo:false});

  const roads = aggregate(rows, "rodovia").slice(0,10);
  Plotly.react("chart-road", [{
    x: roads.map(d => d[0]),
    y: roads.map(d => d[1]),
    type:"bar",
    hovertemplate:"%{x}: %{y}<extra></extra>"
  }], {title:"Acidentes por rodovia", margin:{t:55,r:25,b:55,l:55}}, {responsive:true, displaylogo:false});

  const causes = aggregate(rows, "causa_acidente").slice(0,10).reverse();
  Plotly.react("chart-cause", [{
    x: causes.map(d => d[1]),
    y: causes.map(d => d[0]),
    type:"bar",
    orientation:"h",
    hovertemplate:"%{y}: %{x}<extra></extra>"
  }], {title:"Principais causas", margin:{t:55,r:25,b:55,l:250}}, {responsive:true, displaylogo:false});

  const periods = aggregate(rows, "faixa_horaria");
  Plotly.react("chart-period", [{
    labels: periods.map(d => d[0]),
    values: periods.map(d => d[1]),
    type:"pie",
    hole:.45,
    hovertemplate:"%{label}: %{value} (%{percent})<extra></extra>"
  }], {title:"Distribuição por faixa horária", margin:{t:55,r:25,b:25,l:25}}, {responsive:true, displaylogo:false});

  const geo = rows.filter(d => Number.isFinite(Number(d.latitude)) && Number.isFinite(Number(d.longitude)));
  Plotly.react("chart-map", [{
    x: geo.map(d => d.longitude),
    y: geo.map(d => d.latitude),
    mode:"markers",
    type:"scattergl",
    marker:{
      size:geo.map(d => Math.max(5, Math.min(18, 5 + Number(d.indice_gravidade || 0)))),
      opacity:.6
    },
    text:geo.map(d => `${d.municipio}<br>${d.rodovia}<br>${d.data_inversa}<br>Gravidade: ${d.indice_gravidade}`),
    hovertemplate:"%{text}<extra></extra>"
  }], {
    title:"Distribuição geográfica dos acidentes",
    xaxis:{title:"Longitude"},
    yaxis:{title:"Latitude", scaleanchor:"x", scaleratio:1},
    margin:{t:55,r:30,b:55,l:65}
  }, {responsive:true, displaylogo:false});
}
for (const id of ["municipio","rodovia","mes","fatal"]) document.getElementById(id).addEventListener("change", update);
update();
</script>
</body>
</html>"""
    html = (
        template.replace("__PLOTLY__", plotly_js)
        .replace("__DATA__", json.dumps(data_json, ensure_ascii=False))
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
