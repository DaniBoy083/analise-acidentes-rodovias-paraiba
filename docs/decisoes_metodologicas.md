# Decisões metodológicas

## Unidade de análise

Cada linha da base principal representa uma ocorrência de acidente registrada
pela PRF em 2025.

## Recorte

- Unidade da Federação: Paraíba;
- Período: 1º de janeiro a 31 de dezembro de 2025;
- Rodovias: federais presentes na base da PRF.

## Normalização municipal

As chaves de município são convertidas para maiúsculas, sem acentos e sem
pontuação. Foram aplicadas equivalências históricas:

| Nome encontrado | Nome oficial usado |
|---|---|
| Santarém | Joca Claudino |
| São Domingos de Pombal | São Domingos |
| Olho d'Agua / Olho Dagua | Olho d'Água |

Após as equivalências, a cobertura dos cruzamentos com IBGE e SENATRAN foi de
100%.

## Índice de gravidade

```text
mortos × 5 + feridos graves × 3 + feridos leves
```

A ponderação foi criada apenas para ordenar e comparar ocorrências dentro deste
projeto. Não representa indicador oficial e não estima custo social.

## Rankings proporcionais

Foram calculadas:

- acidentes por 10 mil veículos;
- acidentes por 100 mil habitantes;
- mortes por 100 mil habitantes.

Para os destaques proporcionais foi exigido mínimo de cinco acidentes. O corte
reduz a dominância de ocorrências isoladas, mas taxas de municípios pequenos
continuam sujeitas a grande variabilidade.

## Valores ausentes

- Campos textuais necessários à análise recebem categoria explícita quando
  aplicável;
- Coordenadas e quilometragem inválidas são convertidas para valor ausente;
- Nenhum registro foi removido por valor extremo;
- Acidentes reais com muitas vítimas foram preservados.

## Inferência

O projeto é descritivo. Associações entre horário, pista, frota e gravidade não
devem ser interpretadas como causalidade.
