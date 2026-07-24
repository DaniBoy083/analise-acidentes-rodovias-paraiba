# Guia de construção do dashboard no Power BI

Este documento descreve a etapa final de visualização do projeto **Mapa de
Risco Rodoviário da Paraíba**.

## 1. Arquivos recomendados

### Base fato

- `data/processed/base_analitica_acidentes.csv`

Cada linha representa uma ocorrência de acidente.

### Tabela municipal

- `data/processed/indicadores_municipais.csv`

Contém população, frota e indicadores proporcionais por município.

### Tabelas agregadas

Os arquivos em `data/dashboard` podem ser usados para acelerar a construção de
visuais específicos.

## 2. Importação

No Power BI Desktop:

1. Selecione **Obter dados**;
2. Escolha **Texto/CSV**;
3. Importe os arquivos necessários;
4. Clique em **Transformar dados**;
5. Confira nomes, tipos e valores nulos;
6. Use **Fechar e aplicar**.

## 3. Tipos de dados

Confira principalmente:

- datas como `Data`;
- horários como `Hora` ou `Texto`, conforme a necessidade;
- identificadores como `Texto`;
- latitude e longitude como `Número decimal`;
- contagens como `Número inteiro`;
- taxas como `Número decimal`;
- indicadores booleanos como `Verdadeiro/Falso`.

## 4. Calendário

Crie uma tabela calendário em DAX:

```DAX
Calendario =
ADDCOLUMNS(
    CALENDAR(
        MIN(base_analitica_acidentes[data]),
        MAX(base_analitica_acidentes[data])
    ),
    "Ano", YEAR([Date]),
    "MesNumero", MONTH([Date]),
    "Mes", FORMAT([Date], "MMMM"),
    "AnoMes", FORMAT([Date], "YYYY-MM"),
    "DiaSemanaNumero", WEEKDAY([Date], 2),
    "DiaSemana", FORMAT([Date], "dddd")
)
```

Marque a tabela como tabela de datas e relacione `Calendario[Date]` com a coluna
de data da tabela fato.

Ordene `Calendario[Mes]` por `Calendario[MesNumero]` e `Calendario[DiaSemana]`
por `Calendario[DiaSemanaNumero]`.

## 5. Medidas principais

```DAX
Total Acidentes =
COUNTROWS(base_analitica_acidentes)
```

```DAX
Total Mortos =
SUM(base_analitica_acidentes[mortos])
```

```DAX
Total Feridos Graves =
SUM(base_analitica_acidentes[feridos_graves])
```

```DAX
Total Feridos Leves =
SUM(base_analitica_acidentes[feridos_leves])
```

```DAX
Total Vítimas =
SUM(base_analitica_acidentes[total_vitimas])
```

```DAX
Acidentes Fatais =
CALCULATE(
    [Total Acidentes],
    base_analitica_acidentes[acidente_fatal] = TRUE()
)
```

```DAX
Percentual Acidentes Fatais =
DIVIDE([Acidentes Fatais], [Total Acidentes], 0)
```

```DAX
Índice Médio de Gravidade =
AVERAGE(base_analitica_acidentes[indice_gravidade])
```

```DAX
Mortes por Acidente =
DIVIDE([Total Mortos], [Total Acidentes], 0)
```

## 6. Páginas

### Visão geral

- cartões com KPIs;
- linha mensal;
- barras por rodovia;
- ranking de municípios;
- mapa geográfico;
- segmentações de mês, município e rodovia.

### Análise temporal

- acidentes por mês;
- acidentes por dia da semana;
- acidentes por faixa horária;
- matriz de calor;
- comparação entre finais de semana e demais dias.

### Causas e gravidade

- ranking de causas;
- total de mortes por causa;
- índice médio de gravidade;
- percentual fatal;
- tipo de acidente.

### Rodovias e condições

- acidentes e mortes por BR;
- tipo de pista;
- traçado;
- condição meteorológica;
- fase do dia;
- tabela de trechos críticos.

### Municípios

- ranking absoluto;
- taxa por frota;
- taxa por população;
- dispersão entre frota e acidentes;
- tabela com indicadores municipais.

## 7. Identidade visual

Sugestão alinhada ao projeto:

- fundo: preto ou cinza muito escuro;
- cor de destaque: vermelho;
- textos: branco e cinza-claro;
- cartões com pouco contorno;
- títulos objetivos;
- no máximo seis ou sete visuais principais por página;
- mesma posição para filtros em todas as páginas.

## 8. Validação

Antes de finalizar:

- compare os cartões com os totais do README;
- confira se os filtros afetam todos os visuais esperados;
- valide a ordenação de meses e dias da semana;
- confira formatação percentual;
- verifique o mapa;
- revise títulos, unidades e casas decimais;
- teste a navegação entre páginas;
- exporte uma versão em PDF para revisão.

## 9. Publicação e incorporação no front-end

Após concluir e validar o relatório:

1. Publique o arquivo no Power BI Service;
2. Defina se o conteúdo pode ser realmente público;
3. Para dados públicos, gere uma URL em **Publicar na Web**;
4. No Netlify, crie a variável `VITE_POWER_BI_EMBED_URL` com essa URL;
5. Execute um novo deploy.

O front-end valida o protocolo e o domínio antes de carregar o iframe. Apenas
URLs HTTPS de `app.powerbi.com` e `app.fabric.microsoft.com` são aceitas.

> **Segurança:** a opção "Publicar na Web" não exige autenticação. Qualquer pessoa
> com o link pode visualizar o relatório. Como este projeto usa dados públicos e
> agregados, a publicação é tecnicamente compatível, mas a decisão final deve ser
> revisada antes do deploy.

## 10. Paleta visual sugerida

| Uso | Cor |
|---|---|
| Fundo principal | `#050505` |
| Fundo de cartões | `#141416` |
| Destaque principal | `#D71920` |
| Destaque escuro | `#9E1117` |
| Texto principal | `#F7F7F7` |
| Texto secundário | `#B0B0B5` |

A paleta segue preto, vermelho e branco, inspirados na bandeira do estado da
Paraíba e no front-end demonstrativo presente em `dashboard`.
