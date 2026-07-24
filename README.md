# Mapa de Risco Rodoviário da Paraíba

Projeto final de Análise de Dados sobre acidentes registrados em rodovias
federais da Paraíba em 2025.

O repositório entrega o fluxo completo: fontes brutas, validação de contratos,
limpeza, criação de variáveis, integração entre bases, análise exploratória,
testes, visualizações, dashboard HTML, arquivos preparados para o Looker Studio
e relatório executivo.

## Resultado da execução

| Indicador | Resultado |
|---|---:|
| Acidentes analisados | 1,978 |
| Mortos | 142 |
| Feridos graves | 677 |
| Feridos leves | 1,607 |
| Total de vítimas | 2,426 |
| Acidentes fatais | 127 |
| Percentual de acidentes fatais | 6.42% |
| Municípios com registros | 71 |
| Rodovias identificadas | 11 |
| Cobertura dos cruzamentos | 100% |

## Pergunta principal

> Quais municípios, rodovias, períodos e condições apresentam maior risco de
> acidentes graves nas rodovias federais da Paraíba?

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

## Fontes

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

- [`reports/dashboard_interativo.html`](reports/dashboard_interativo.html):
  dashboard local com filtros;
- [`reports/relatorio_executivo.md`](reports/relatorio_executivo.md):
  relatório com metodologia e insights;
- [`reports/analise_acidentes_paraiba.xlsx`](reports/analise_acidentes_paraiba.xlsx):
  pasta de trabalho executiva;
- [`notebooks/01_analise_completa.ipynb`](notebooks/01_analise_completa.ipynb):
  notebook executado;
- [`data/processed/base_analitica_acidentes.csv`](data/processed/base_analitica_acidentes.csv):
  base no nível de ocorrência;
- [`data/processed/indicadores_municipais.csv`](data/processed/indicadores_municipais.csv):
  indicadores municipais;
- [`data/dashboard`](data/dashboard): tabelas prontas para o Looker Studio;
- [`reports/figures`](reports/figures): oito visualizações em PNG;
- [`reports/data_quality_report.json`](reports/data_quality_report.json):
  relatório automatizado de qualidade;
- [`docs/dicionario_dados.md`](docs/dicionario_dados.md):
  dicionário da base final.

## O que ainda depende do usuário

A única etapa que exige acesso à conta pessoal é a publicação do dashboard no
**Looker Studio**. As tabelas, métricas, páginas e instruções estão prontas em
[`docs/guia_looker_studio.md`](docs/guia_looker_studio.md).

Também será necessário criar o repositório no GitHub e, se desejado, ativar o
GitHub Pages apontando para `dashboard/index.html`.

## Arquitetura

O projeto usa uma organização inspirada em Arquitetura Limpa:

```text
src/road_risk/
├── domain/          # regras puras, normalização, métricas e features
├── application/     # casos de uso, pipeline, análise e qualidade
├── infrastructure/  # leitura, escrita, segurança de arquivos
├── presentation/    # gráficos e dashboard
├── interfaces/      # CLI
├── config.py
└── exceptions.py
```

As dependências apontam para dentro: regras de domínio não conhecem CLI,
arquivos ou detalhes de apresentação.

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

Windows:

```powershell
.venv\Scripts\activate
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### 2. Instalar

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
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

### 5. Abrir o dashboard

Abra diretamente no navegador:

```text
reports/dashboard_interativo.html
```

ou:

```text
dashboard/index.html
```

## Princípios de código e design

- Funções com responsabilidade única;
- Separação entre domínio, aplicação, infraestrutura e apresentação;
- Tipagem estática e estruturas imutáveis para configurações;
- Validação explícita de contratos de dados;
- Junções validadas como `many_to_one` e `one_to_one`;
- Escrita atômica de CSV e JSON;
- Restrições de extensão, tamanho e raiz de escrita;
- Sem segredos, macros ou execução dinâmica;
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

## Autor

**Daniel Costa Carvalho Martins**

Estudante de Ciência da Computação e Analista de Dados em formação.

## Licença

Código sob licença MIT. As bases mantêm os termos e a atribuição das
instituições responsáveis.
