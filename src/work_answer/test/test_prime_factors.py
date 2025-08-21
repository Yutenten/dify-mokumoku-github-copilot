"""素因数分解関数のテストモジュール（pytest対応）.

このモジュールでは整数の素因数分解機能のテストを実施します.
小さな数から大きな数まで様々な入力値での動作検証とエラーケースの確認を行います.
"""

import os
import sys

import pytest

# NOTE: パスを追加して、テスト対象のモジュールをインポートできるようにする
sys.path.append(
    os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "test")
)

from exercises.test.exercise_copilot import prime_factors


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (2, [2]),
        (3, [3]),
        (4, [2, 2]),
        (6, [2, 3]),
        (8, [2, 2, 2]),
        (9, [3, 3]),
        (10, [2, 5]),
        (12, [2, 2, 3]),
        (15, [3, 5]),
        (16, [2, 2, 2, 2]),
        (18, [2, 3, 3]),
        (60, [2, 2, 3, 5]),
        (100, [2, 2, 5, 5]),
    ],
)
def test_prime_factors_basic(n: int, expected: list[int]) -> None:
    """基本的な素因数分解のテスト.

    Args:
    ----
        n (int): 素因数分解する整数
        expected (list): 期待される素因数のリスト

    """
    assert prime_factors(n) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (17, [17]),
        (97, [97]),
        (1, [1]),  # prime_factorsは1を返す実装の場合
        (999, [3, 3, 3, 37]),
    ],
)
def test_prime_factors_edge_cases(n: int, expected: list[int]) -> None:
    """素因数分解のエッジケーステスト.

    Args:
    ----
        n (int): 素因数分解する整数（素数、1、大きな複合数など）
        expected (list): 期待される素因数のリスト

    """
    assert prime_factors(n) == expected


@pytest.mark.parametrize(
    ("n", "exc"),
    [
        (0, ValueError),
        (-5, ValueError),
        (3.5, TypeError),
    ],
)
def test_prime_factors_exceptions(n: int | float, exc: type[Exception]) -> None:
    """例外が発生することのテスト.

    Args:
    ----
        n (int or float): テスト値（無効な入力）
        exc (Exception): 期待される例外クラス

    """
    with pytest.raises(exc):
        prime_factors(n)  # type: ignore[arg-type]


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_prime_factors_performance() -> None:
    """素因数分解のパフォーマンステスト（pytest-benchmark使用）.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_prime_factors_many_numbers() -> None:
    """100から299までの素因数分解を多数回実行するパフォーマンステスト.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass
