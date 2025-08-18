from fincalc_step2 import calculate_compound_savings


#
# 計算の正確性
#
def test_compound_manual() -> None:
    """計算の正確性."""
    # 机上計算との比較.
    # (100000 * 1.05) + 50000 = 155000
    # (155000 * 1.05) + 50000 = 212750
    # (212750 * 1.05) + 50000 = 273387.5 -> 273388
    assert calculate_compound_savings(100000, 0.05, 50000, 3) == 273388
