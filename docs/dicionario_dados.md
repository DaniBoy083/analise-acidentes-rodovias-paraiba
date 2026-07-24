# Dicionário de dados

Base: `data/processed/base_analitica_acidentes.csv`.

| Campo | Tipo | Origem | Descrição | Ausentes |
|---|---|---|---|---:|
| `id` | int64 | PRF | Identificador único da ocorrência na base da PRF. | 0 |
| `data_inversa` | object | PRF | Data original da ocorrência no formato ISO. | 0 |
| `dia_semana` | object | PRF | Dia da semana informado pela PRF. | 0 |
| `horario` | object | PRF | Horário original da ocorrência. | 0 |
| `uf` | object | PRF | Unidade da Federação. | 0 |
| `br` | int64 | PRF | Número da rodovia federal. | 0 |
| `km` | float64 | PRF | Quilômetro da ocorrência convertido para número. | 0 |
| `municipio` | object | PRF | Município informado pela PRF. | 0 |
| `causa_acidente` | object | PRF | Causa principal registrada para o acidente. | 0 |
| `tipo_acidente` | object | PRF | Tipo de acidente registrado. | 0 |
| `classificacao_acidente` | object | PRF | Classificação original da PRF. | 0 |
| `fase_dia` | object | PRF | Fase do dia no momento do acidente. | 0 |
| `sentido_via` | object | PRF | Sentido da via. | 0 |
| `condicao_metereologica` | object | PRF | Condição meteorológica registrada na fonte. | 0 |
| `tipo_pista` | object | PRF | Tipo de pista. | 0 |
| `tracado_via` | object | PRF | Traçado da via, podendo conter múltiplas categorias. | 0 |
| `uso_solo` | object | PRF | Indicação de uso do solo/área urbanizada. | 0 |
| `pessoas` | int64 | PRF | Quantidade de pessoas envolvidas. | 0 |
| `mortos` | int64 | PRF | Quantidade de mortos. | 0 |
| `feridos_leves` | int64 | PRF | Quantidade de feridos leves. | 0 |
| `feridos_graves` | int64 | PRF | Quantidade de feridos graves. | 0 |
| `ilesos` | int64 | PRF | Quantidade de pessoas ilesas. | 0 |
| `ignorados` | int64 | PRF | Quantidade de pessoas com condição ignorada. | 0 |
| `feridos` | int64 | PRF | Total de feridos informado pela fonte. | 0 |
| `veiculos` | int64 | PRF | Quantidade de veículos envolvidos. | 0 |
| `latitude` | float64 | PRF | Latitude decimal. | 0 |
| `longitude` | float64 | PRF | Longitude decimal. | 0 |
| `regional` | object | PRF | Regional da PRF. | 0 |
| `delegacia` | object | PRF | Delegacia da PRF. | 0 |
| `uop` | object | PRF | Unidade Operacional da PRF. | 0 |
| `data` | object | Derivada | Data convertida para datetime. | 0 |
| `hora` | int64 | Derivada | Hora inteira de 0 a 23. | 0 |
| `data_hora` | object | Derivada | Data e horário combinados. | 0 |
| `ano` | int64 | Derivada | Ano da ocorrência. | 0 |
| `mes_numero` | int64 | Derivada | Número do mês para ordenação. | 0 |
| `mes_nome` | object | Derivada | Nome do mês. | 0 |
| `trimestre` | object | Derivada | Trimestre da ocorrência. | 0 |
| `dia_mes` | int64 | Derivada | Dia do mês. | 0 |
| `dia_semana_norm` | object | Derivada | Dia da semana normalizado sem acentos. | 0 |
| `fim_de_semana` | bool | Derivada | Verdadeiro para sábado ou domingo. | 0 |
| `faixa_horaria` | object | Derivada | Madrugada, manhã, tarde ou noite. | 0 |
| `turno_binario` | object | Derivada | Agrupamento entre dia e noite/madrugada. | 0 |
| `total_vitimas` | int64 | Derivada | Soma de mortos, feridos graves e feridos leves. | 0 |
| `acidente_fatal` | bool | Derivada | Verdadeiro quando houve ao menos uma morte. | 0 |
| `acidente_com_vitimas` | bool | Derivada | Verdadeiro quando houve vítima registrada. | 0 |
| `indice_gravidade` | int64 | Derivada | Mortos × 5 + feridos graves × 3 + feridos leves. | 0 |
| `taxa_fatalidade_acidente` | float64 | Derivada | Mortos divididos por pessoas envolvidas, em percentual. | 0 |
| `municipio_norm` | object | Derivada | Chave municipal normalizada. | 0 |
| `condicao_tempo_grupo` | object | Derivada | Agrupamento entre tempo claro/sol e demais condições. | 0 |
| `tracado_categoria` | object | Derivada | Agrupamento simplificado do traçado: curva, reta ou outros. | 0 |
| `classificacao_padronizada` | object | Derivada | Classificação reconstruída a partir de mortos e feridos. | 0 |
| `rodovia` | object | Derivada | Identificador textual no padrão BR-000. | 0 |
| `codigo_ibge` | int64 | IBGE | Código oficial do município. | 0 |
| `populacao_2025` | int64 | IBGE | Estimativa populacional municipal de 2025. | 0 |
| `frota_total` | int64 | SENATRAN | Frota total municipal em dezembro de 2025. | 0 |
| `motocicleta` | int64 | SENATRAN | Quantidade municipal de motocicletas. | 0 |
| `motoneta` | int64 | SENATRAN | Quantidade municipal de motonetas. | 0 |
| `taxa_municipal_acidentes_10_mil_veiculos` | float64 | Derivada | Taxa municipal calculada com o total anual de acidentes. | 0 |
| `taxa_municipal_mortes_100_mil_habitantes` | float64 | Derivada | Taxa municipal anual de mortes por população. | 0 |