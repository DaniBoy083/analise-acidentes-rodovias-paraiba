# Arquitetura do projeto

## Objetivo

Separar regras analíticas, orquestração, acesso a dados e apresentação para
reduzir acoplamento, facilitar testes e permitir a troca de uma fonte ou
interface sem reescrever o domínio.

## Camadas

### Domínio

`src/road_risk/domain`

Contém regras sem dependência de caminhos ou interfaces:

- normalização de textos e municípios;
- criação de variáveis temporais e de gravidade;
- cálculo de taxas e indicadores municipais.

### Aplicação

`src/road_risk/application`

Coordena os casos de uso:

- execução do pipeline;
- agregações;
- geração de KPIs e insights;
- relatório de qualidade.

### Infraestrutura

`src/road_risk/infrastructure`

Implementa detalhes externos:

- leitura de CSV, XLSX e PDF;
- validação de arquivos e colunas;
- checksums;
- escrita atômica;
- proteção contra saída fora da raiz.

### Apresentação

`src/road_risk/presentation`

Transforma resultados em:

- gráficos PNG;
- dashboard HTML responsivo e filtrável.

### Interfaces

`src/road_risk/interfaces`

Expõe a aplicação por linha de comando, sem inserir regras de negócio na CLI.

## Fluxo de dependências

```text
interfaces ─┐
presentation├──> application ───> domain
infrastructure ┘
```

A camada de domínio não importa infraestrutura ou apresentação.

## Contratos

As fontes são validadas antes do processamento. O pipeline falha de forma
explícita quando:

- uma coluna obrigatória não existe;
- o arquivo possui extensão inesperada;
- o arquivo excede o limite definido;
- a extração populacional não retorna os 223 municípios da Paraíba;
- uma junção viola a cardinalidade esperada.

## Reprodutibilidade

Todos os artefatos processados podem ser recriados com:

```bash
python -m road_risk.interfaces.cli --root .
```

O manifesto de fontes registra URL e SHA-256 dos arquivos brutos.
