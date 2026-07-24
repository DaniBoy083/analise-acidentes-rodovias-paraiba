# Relatório executivo - Mapa de Risco Rodoviário da Paraíba

## Escopo

Este relatório analisa os acidentes registrados pela Polícia Rodoviária Federal
nas rodovias federais da Paraíba entre 1º de janeiro e 31 de dezembro de 2025.
A base de ocorrências foi cruzada com a frota municipal da SENATRAN e com a
população estimada pelo IBGE.

## Qualidade e cobertura

- 1,978 ocorrências estaduais;
- 71 municípios com acidentes;
- 223 municípios presentes nas bases populacional e de frota;
- 100% de correspondência nos cruzamentos;
- nenhum identificador de acidente duplicado;
- nenhum valor ausente nas chaves finais de população, frota ou código IBGE.

## Panorama geral

Foram identificados **1,978 acidentes**, com
**142 mortes**, **677 feridos
graves** e **1,607 feridos leves**. Ao todo,
**2,426 vítimas** foram contabilizadas.

Os **127 acidentes fatais** representaram
**6.42%** das ocorrências.

![Acidentes por mês](figures/01_acidentes_por_mes.png)

## Distribuição temporal

Janeiro teve o maior número de ocorrências, com **198 acidentes**.

O período de noite ou madrugada concentrou
**9.21%** de acidentes
fatais, aproximadamente o dobro dos
**4.64%** observados durante o dia.
A gravidade média também foi superior: **2.41**
contra **2.06**.

Nos finais de semana, o percentual fatal foi
**8.78%**, comparado a
**5.36%** nos demais dias.

![Dia e horário](figures/06_mapa_calor_dia_horario.png)

## Rodovias

A BR-230 concentrou **1.191 acidentes**, **75 mortes** e **1.475 vítimas**,
sendo a rodovia com maior volume absoluto. A BR-101 veio em seguida.

O volume absoluto não deve ser interpretado como risco por quilômetro ou por
fluxo, pois o projeto não dispõe de extensão exposta nem de volume médio
diário de tráfego.

![Acidentes por rodovia](figures/02_acidentes_por_rodovia.png)

## Causas

As causas mais frequentes foram relacionadas à ausência de reação e reação
tardia ou ineficiente do condutor. Entre causas com pelo menos 20 ocorrências,
a ultrapassagem indevida apresentou a maior gravidade média,
**4,17**, com **24 acidentes**, **6 mortes** e **18 feridos graves**.

![Principais causas](figures/03_principais_causas.png)

## Condições da via

Pistas simples apresentaram:

- **9.34%** de acidentes fatais;
- gravidade média de **2.47**.

Em pistas duplas, os valores foram:

- **4.63%** de acidentes fatais;
- gravidade média de **2.05**.

A diferença é descritiva e pode refletir diversos fatores não controlados,
como velocidade, geometria, tráfego e localização.

## Municípios

João Pessoa teve o maior volume absoluto, com **543 acidentes**. Cabedelo,
Campina Grande, Bayeux e Santa Rita aparecem em seguida.

![Ranking absoluto](figures/04_ranking_municipios_absoluto.png)

Para comparar municípios de portes diferentes, foi calculada a taxa por frota.
Entre municípios com pelo menos cinco acidentes, Riachão do Bacamarte
apresentou **86,06 acidentes por 10 mil veículos**.

São Miguel de Taipu apresentou a maior taxa de mortes entre os municípios
elegíveis: **54,74 mortes por 100 mil habitantes**, baseada em 4 mortes e 7
acidentes. O baixo denominador exige cautela.

![Ranking proporcional](figures/05_ranking_municipios_taxa.png)

## Frota e acidentes

A correlação de Pearson entre frota municipal e acidentes foi **0,923**,
indicando que municípios com maior frota tendem a apresentar mais registros.
Esse resultado é esperado em parte pela maior exposição, mas não demonstra
causalidade nem mede o fluxo nas rodovias.

![Frota e acidentes](figures/08_frota_vs_acidentes.png)

## Conclusões

Os dados sustentam três prioridades exploratórias:

1. investigar intervenções em períodos noturnos, madrugadas e finais de semana;
2. aprofundar o estudo de pistas simples e causas de alta gravidade, como
   ultrapassagens indevidas;
3. analisar trechos da BR-230 e municípios com altas taxas utilizando dados de
   fluxo, extensão e fiscalização.

## Limitações

- ausência de volume de tráfego e extensão exposta;
- taxas instáveis em municípios pequenos;
- possíveis diferenças de preenchimento administrativo;
- inexistência de controle para confundidores;
- análise restrita a um único ano;
- índice de gravidade criado apenas para exploração.

## Próximos passos

- acrescentar dados de 2021 a 2026;
- integrar volume médio diário de tráfego do DNIT;
- calcular taxas por quilômetro e por veículo-quilômetro;
- investigar trechos críticos em janelas de quilometragem;
- concluir, publicar e incorporar o painel no Power BI;
- automatizar a atualização anual.
