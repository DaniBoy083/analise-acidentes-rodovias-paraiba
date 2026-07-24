# Mapa de Risco Rodoviário da Paraíba

Projeto final de Análise de Dados sobre acidentes registrados em rodovias
federais da Paraíba em 2025.

O repositório entrega o fluxo completo de dados: fontes brutas, validação de
contratos, limpeza, criação de variáveis, integração entre bases, análise
exploratória, testes, visualizações auxiliares, arquivos preparados para o
**Power BI** e relatório executivo.

A visualização final do projeto será desenvolvida no **Microsoft Power BI
Desktop**, utilizando as tabelas tratadas e agregadas disponíveis no diretório
[`data/dashboard`](data/dashboard).

## Resultado da execução

| Indicador | Resultado |
|---|---:|
| Acidentes analisados | 1.978 |
| Mortos | 142 |
| Feridos graves | 677 |
| Feridos leves | 1.607 |
| Total de vítimas | 2.426 |
| Acidentes fatais | 127 |
| Percentual de acidentes fatais | 6,42% |
| Municípios com registros | 71 |
| Rodovias identificadas | 11 |
| Cobertura dos cruzamentos | 100% |

## Pergunta principal

> Quais municípios, rodovias, períodos e condições apresentam maior risco de
> acidentes graves nas rodovias federais da Paraíba?

## Objetivo

Analisar padrões temporais, geográficos e estruturais relacionados aos
acidentes ocorridos em rodovias federais da Paraíba, combinando dados da PRF,
da SENATRAN e do IBGE.

O projeto busca transformar dados públicos em indicadores que ajudem a
identificar:

- rodovias e municípios com maior concentração de acidentes;
- períodos com maior frequência e gravidade;
- causas associadas a acidentes graves;
- diferenças entre valores absolutos e taxas proporcionais;
- condições da via relacionadas à gravidade;
- possíveis trechos prioritários para ações preventivas.

## Principais achados

- Janeiro apresentou o maior número de ocorrências: **198 acidentes**.
- A **BR-230** concentrou **1.191 acidentes**, cerca de 60% da base estadual.
- Acidentes à noite ou de madrugada tiveram **9,21%** de ocorrências fatais,
  contra **4,64%** durante o dia.
- Finais de semana tiveram **8,78%** de acidentes fatais, contra **5,36%** nos
  demais dias.
- Pistas simples apresentaram gravidade média de **2,47** e percentual fatal de
  **9,34%**, superiores aos valores observados em pistas duplas.
- Entre causas com pelo menos 20 ocorrências, **ultrapassagem indevida**
  apresentou a maior gravidade média: **4,17**.
- João Pessoa concentrou o maior total absoluto, com **543 acidentes**.
- Entre municípios com pelo menos cinco registros, Riachão do Bacamarte teve a
  maior taxa por frota, com **86,06 acidentes por 10 mil veículos**.
- A correlação entre frota municipal e quantidade de acidentes foi **0,923**.
  Isso indica associação forte, mas não demonstra causalidade.

As taxas de municípios pequenos devem ser interpretadas com cautela. O corte de
cinco acidentes reduz oscilações extremas, mas não elimina a instabilidade
estatística.

## Fontes dos dados

1. **PRF:** acidentes de 2025 agrupados por ocorrência;
2. **SENATRAN:** frota por município e tipo de veículo, dezembro de 2025;
3. **IBGE:** estimativas populacionais municipais de 2025.

Os arquivos, URLs, datas e checksums SHA-256 estão documentados em
[`data/raw/SOURCE_MANIFEST.json`](data/raw/SOURCE_MANIFEST.json).

> Observação de proveniência: a página oficial da PRF aponta para um arquivo no
> Google Drive. Como esse download não estava acessível no ambiente de
> execução, foi utilizada uma cópia pública integral. A base foi validada pelo
> período completo de 2025, esquema, quantidade de registros e unicidade dos
> identificadores. A URL oficial continua registrada no manifesto.

## Entregáveis prontos

- [`reports/relatorio_executivo.md`](reports/relatorio_executivo.md): relatório
  com metodologia, resultados e principais insights;
- [`reports/analise_acidentes_paraiba.xlsx`](reports/analise_acidentes_paraiba.xlsx):
  pasta de trabalho executiva com indicadores e tabelas;
- [`notebooks/01_analise_completa.ipynb`](notebooks/01_analise_completa.ipynb):
  notebook executado e documentado;
- [`data/processed/base_analitica_acidentes.csv`](data/processed/base_analitica_acidentes.csv):
  base tratada no nível de ocorrência;
- [`data/processed/indicadores_municipais.csv`](data/processed/indicadores_municipais.csv):
  indicadores municipais consolidados;
- [`data/dashboard`](data/dashboard): tabelas agregadas e preparadas para
  importação no Power BI;
- [`reports/figures`](reports/figures): visualizações exploratórias em PNG;
- [`reports/data_quality_report.json`](reports/data_quality_report.json):
  relatório automatizado de qualidade;
- [`docs/dicionario_dados.md`](docs/dicionario_dados.md): dicionário da base
  final;
- [`docs/guia_power_bi.md`](docs/guia_power_bi.md): planejamento do modelo e das
  páginas do dashboard no Power BI.

O arquivo [`reports/dashboard_interativo.html`](reports/dashboard_interativo.html)
permanece no projeto apenas como visualização auxiliar e validação exploratória.
Ele não representa a entrega visual final.

## Front-end demonstrativo

O diretório [`dashboard`](dashboard) contém uma landing page responsiva criada
com **TypeScript puro, HTML semântico e CSS responsivo**. A identidade visual usa preto, vermelho e branco,
inspirados nas cores da bandeira da Paraíba.

O front-end apresenta KPIs, gráficos SVG gerados a partir das tabelas tratadas,
principais insights e uma área segura para incorporar o relatório publicado do
Power BI. Nenhum dado é alterado pelo site: ele funciona exclusivamente como
camada de apresentação.

Para executar localmente:

```bash
cd dashboard
npm install
npm run dev
```

Para gerar a versão de produção:

```bash
npm run build
```

A configuração do Netlify está em [`netlify.toml`](netlify.toml). O deploy usa
`dashboard/dist` e executa o build automaticamente.

Para incorporar o Power BI, configure `VITE_POWER_BI_EMBED_URL` conforme o
arquivo [`dashboard/.env.example`](dashboard/.env.example). Use a opção
**Publicar na Web** somente quando os dados puderem ser expostos publicamente.

## Etapa final no Power BI

A etapa restante é a construção do arquivo `.pbix` no **Power BI Desktop**.

As tabelas disponíveis em [`data/dashboard`](data/dashboard) foram organizadas
para reduzir transformações manuais e facilitar a criação do modelo analítico.
A base detalhada também pode ser importada diretamente de
[`data/processed/base_analitica_acidentes.csv`](data/processed/base_analitica_acidentes.csv).

### Modelo recomendado

Utilize um modelo estrela com:

- `base_analitica_acidentes` como tabela fato principal;
- uma dimensão de calendário criada no Power BI;
- dimensões opcionais de município, rodovia, causa e condição da via;
- `indicadores_municipais` como tabela agregada para análises proporcionais.

Evite relacionamentos muitos-para-muitos quando uma dimensão única puder ser
criada.

### Páginas sugeridas

#### Página 1 — Visão geral

- Total de acidentes;
- Total de mortos;
- Total de feridos graves;
- Total de vítimas;
- Percentual de acidentes fatais;
- Índice médio de gravidade;
- Evolução mensal;
- Ranking de rodovias;
- Mapa dos acidentes.

#### Página 2 — Análise temporal

- Acidentes por mês;
- Acidentes por dia da semana;
- Acidentes por faixa horária;
- Comparação entre dias úteis e finais de semana;
- Matriz entre dia da semana e faixa horária;
- Evolução da gravidade.

#### Página 3 — Causas e gravidade

- Principais causas;
- Mortes por causa;
- Feridos graves por causa;
- Tipos de acidente;
- Taxa de fatalidade;
- Índice médio de gravidade.

#### Página 4 — Rodovias e condições da via

- Acidentes por BR;
- Mortes por BR;
- Trechos críticos;
- Tipo de pista;
- Traçado da via;
- Condição meteorológica;
- Fase do dia.

#### Página 5 — Municípios

- Ranking absoluto de acidentes;
- Acidentes por 10 mil veículos;
- Mortes por 100 mil habitantes;
- Relação entre frota e acidentes;
- Participação de motocicletas na frota;
- Tabela detalhada com filtros.

### Segmentações recomendadas

- Mês;
- Município;
- Rodovia;
- Dia da semana;
- Faixa horária;
- Causa;
- Tipo de acidente;
- Condição meteorológica;
- Tipo de pista;
- Acidente fatal.

### Medidas DAX iniciais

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

Os nomes das tabelas e colunas devem ser confirmados no Power BI após a
importação, pois o programa pode ajustar caracteres especiais automaticamente.

## Arquitetura

O projeto usa uma organização inspirada em Arquitetura Limpa:

```text
src/road_risk/
├── domain/          # regras puras, normalização, métricas e features
├── application/     # casos de uso, pipeline, análise e qualidade
├── infrastructure/  # leitura, escrita e segurança de arquivos
├── presentation/    # gráficos e artefatos de apresentação
├── interfaces/      # interface de linha de comando
├── config.py
└── exceptions.py
```

As dependências apontam para dentro: regras de domínio não conhecem CLI,
arquivos, bibliotecas de visualização ou detalhes de apresentação.

A descrição completa está em
[`docs/arquitetura.md`](docs/arquitetura.md).

## Estrutura do repositório

```text
analise-acidentes-rodovias-paraiba/
├── .github/workflows/ci.yml
├── dashboard/
│   └── index.html
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── dashboard/
├── docs/
├── notebooks/
├── reports/
│   └── figures/
├── scripts/
├── src/road_risk/
├── tests/
├── pyproject.toml
├── requirements.txt
├── Makefile
└── README.md
```

## Como executar

### 1. Criar o ambiente virtual

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### 2. Instalar as dependências

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Alternativamente:

```bash
python -m pip install -r requirements.txt
```

### 3. Executar o pipeline

```bash
python -m road_risk.interfaces.cli --root .
```

Ou:

```bash
make run
```

### 4. Verificar os resultados

```bash
pytest
python scripts/verify_project.py
```

### 5. Abrir o notebook

```bash
jupyter notebook notebooks/01_analise_completa.ipynb
```

### 6. Importar os dados no Power BI

No Power BI Desktop:

1. Acesse **Página Inicial > Obter dados > Texto/CSV**;
2. Importe a base detalhada de `data/processed`;
3. Importe as tabelas agregadas necessárias de `data/dashboard`;
4. Confira os tipos de dados no Power Query;
5. Crie os relacionamentos;
6. Adicione as medidas DAX;
7. Monte as páginas do relatório;
8. Salve o arquivo `.pbix` fora das pastas ignoradas pelo Git, caso deseje
   versioná-lo.

O planejamento detalhado está em
[`docs/guia_power_bi.md`](docs/guia_power_bi.md).

## Princípios de código e design

- Funções com responsabilidade única;
- Separação entre domínio, aplicação, infraestrutura e apresentação;
- Tipagem estática e estruturas imutáveis para configurações;
- Validação explícita de contratos de dados;
- Junções validadas como `many_to_one` e `one_to_one`;
- Escrita atômica de CSV e JSON;
- Restrições de extensão, tamanho e raiz de escrita;
- Ausência de segredos, macros ou execução dinâmica;
- Testes unitários e validação de artefatos;
- Automação de qualidade com Ruff, mypy, Bandit e GitHub Actions;
- Dados brutos preservados e rastreados por checksum.

## Índice de gravidade

Foi adotado um indicador exploratório:

```text
índice = mortos × 5 + feridos graves × 3 + feridos leves × 1
```

Ele facilita comparações internas, mas **não é um indicador oficial da PRF** e
não deve ser tratado como medida causal ou normativa.

## Limitações

- A frota registrada não equivale ao fluxo real de veículos nas rodovias;
- A população residente não representa todas as pessoas que circulam em um
  município;
- Não há exposição por quilômetro percorrido ou volume médio diário de tráfego;
- Municípios pequenos geram taxas mais instáveis;
- Registros administrativos podem conter subnotificação ou diferenças de
  preenchimento;
- Correlação não implica causalidade;
- O estudo descreve 2025 e não deve ser generalizado automaticamente para
  outros anos.

## Próximas etapas

- Construir o dashboard no Power BI;
- Salvar o arquivo `.pbix` na pasta `reports/power_bi`;
- Exportar uma versão em PDF para apresentação;
- Publicar capturas do dashboard no README;
- Criar o repositório remoto no GitHub;
- Adicionar o projeto ao portfólio.

## Autor

**Daniel Costa Carvalho Martins**

Estudante de Ciência da Computação e Analista de Dados em formação.

## Licença

Código sob licença MIT. As bases mantêm os termos e a atribuição das
instituições responsáveis.
