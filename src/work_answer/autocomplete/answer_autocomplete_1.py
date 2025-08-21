# =============================================================================
# 問題1: 基本計算 - 足し算と掛け算
# =============================================================================
"""基本計算の説明と実行手順.

add_and_multiply(5, 3, 2)  # 期待される出力: 16
add_and_multiply(10, 5, 3)  # 期待される出力: 45
"""

# 2つの数を足して、その結果に別の数を掛ける関数


def add_and_multiply(
    a: float | int, b: float | int, multiplier: float | int
) -> float | int:
    """aとbを足して、その結果にmultiplierを掛ける.

    Args:
    ----
        a (int/float): 加算する最初の数値
        b (int/float): 加算する2番目の数値
        multiplier (int/float): 加算結果に掛ける乗数

    Returns:
    -------
        int/float: 計算結果 (a + b) * multiplier

    Examples:
    --------
        >>> add_and_multiply(5, 3, 2)
        16
        >>> add_and_multiply(10, 5, 3)
        45

    """
    # NOTE: まず2つの値を加算し、その結果に乗数を掛ける
    result = (a + b) * multiplier
    return result


print(add_and_multiply(5, 3, 2))
