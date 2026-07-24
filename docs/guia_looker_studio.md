# Guia para finalizar no Looker Studio

Os arquivos da pasta `data/dashboard` já estão agregados e preparados.

## Opção recomendada

Envie os CSVs para uma pasta no Google Drive e abra cada um no Google Sheets.
Depois, no Looker Studio:

1. Crie um relatório em branco;
2. Adicione as planilhas como fontes;
3. Confira tipos de datas, números e campos booleanos;
4. Monte as páginas abaixo;
5. Ative a interação de filtro entre os gráficos;
6. Publique e registre o link no README.

## Página 1 - Visão geral

Fonte principal: `mapa_acidentes.csv` ou `base_analitica_acidentes.csv`.

Cartões:

- contagem distinta de `id`;
- soma de `mortos`;
- soma de `feridos_graves`;
- soma de `total_vitimas`;
- soma de `acidente_fatal`;
- média de `indice_gravidade`.

Gráficos:

- série temporal por `data_inversa`;
- barras por `rodovia`;
- barras por `municipio`;
- mapa por `latitude` e `longitude`.

## Página 2 - Tempo

Fonte: `evolucao_mensal.csv` e `dia_semana_faixa_horaria.csv`.

- linha de acidentes por mês;
- colunas de mortos e feridos graves;
- tabela dinâmica dia da semana × faixa horária;
- filtro por mês, dia e faixa.

## Página 3 - Causas e gravidade

Fonte: `causas.csv`, `tipos_acidente.csv` e `tipos_pista.csv`.

- causas mais frequentes;
- gravidade média por causa;
- percentual de acidentes fatais;
- tipos de acidente;
- comparação por tipo de pista.

## Página 4 - Municípios

Fonte: `municipios.csv`.

- ranking absoluto por acidentes;
- acidentes por 10 mil veículos;
- mortes por 100 mil habitantes;
- dispersão `frota_total` × `acidentes`;
- tabela com população, frota, vítimas e taxas.

Aplique filtro `elegivel_ranking = verdadeiro` nos rankings proporcionais.

## Página 5 - Mapa

Fonte: `mapa_acidentes.csv`.

Dimensão geográfica:

- latitude;
- longitude.

Campos de detalhe:

- município;
- rodovia;
- km;
- data;
- causa;
- tipo;
- índice de gravidade.

## Ordenação

Use `mes_numero` para ordenar `mes_nome`. Para os dias da semana, crie um campo
calculado de ordem caso seja necessário.

## Identidade visual

Utilize fundo claro, bastante espaço, títulos objetivos e o mesmo formato de
números em todas as páginas. Evite excesso de cores e mantenha contraste
adequado.
