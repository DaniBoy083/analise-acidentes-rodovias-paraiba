import pandas as pd

from road_risk.domain.metrics import safe_rate


def test_safe_rate_handles_zero_denominator() -> None:
    result = safe_rate(
        pd.Series([10, 5]),
        pd.Series([100, 0]),
        100,
    )
    assert result.iloc[0] == 10
    assert result.iloc[1] == 0
