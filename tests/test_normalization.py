from road_risk.domain.normalization import (
    normalize_municipality,
    normalize_text,
)


def test_normalize_text_removes_accents_and_punctuation() -> None:
    assert normalize_text(" João  Pessoa ") == "JOAO PESSOA"
    assert normalize_text("Olho d'Água") == "OLHO D AGUA"


def test_legacy_municipality_aliases() -> None:
    assert normalize_municipality("Santarém") == "JOCA CLAUDINO"
    assert normalize_municipality("São Domingos de Pombal") == "SAO DOMINGOS"
