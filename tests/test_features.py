import pandas as pd

from road_risk.config import AnalysisConfig
from road_risk.domain.features import add_accident_features


def test_severity_and_temporal_features() -> None:
    frame = pd.DataFrame(
        [
            {
                "id": 1,
                "data_inversa": "2025-01-04",
                "dia_semana": "sábado",
                "horario": "23:30:00",
                "uf": "PB",
                "br": 230,
                "km": "10,5",
                "municipio": "João Pessoa",
                "causa_acidente": "Teste",
                "tipo_acidente": "Teste",
                "classificacao_acidente": "Com Vítimas Fatais",
                "fase_dia": "Plena Noite",
                "sentido_via": "Crescente",
                "condicao_metereologica": "Céu Claro",
                "tipo_pista": "Dupla",
                "tracado_via": "Reta",
                "uso_solo": "Sim",
                "pessoas": 4,
                "mortos": 1,
                "feridos_leves": 2,
                "feridos_graves": 1,
                "ilesos": 0,
                "ignorados": 0,
                "feridos": 3,
                "veiculos": 2,
                "latitude": "-7,1",
                "longitude": "-34,8",
                "regional": "PB",
                "delegacia": "PB",
                "uop": "PB",
            }
        ]
    )
    result = add_accident_features(frame, AnalysisConfig())
    assert result.loc[0, "indice_gravidade"] == 10
    assert bool(result.loc[0, "fim_de_semana"]) is True
    assert result.loc[0, "faixa_horaria"] == "Noite"
    assert result.loc[0, "municipio_norm"] == "JOAO PESSOA"
