class RoadRiskError(Exception):
    """Erro-base do domínio da aplicação."""


class DataContractError(RoadRiskError):
    """A fonte de dados não atende ao contrato esperado."""


class UnsafePathError(RoadRiskError):
    """Um caminho solicitado está fora da raiz autorizada."""
