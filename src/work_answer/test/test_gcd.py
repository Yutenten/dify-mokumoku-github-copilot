"""最大公約数関数のテストモジュール（pytest対応）.

このモジュールでは、ユークリッドの互除法を使用した最大公約数（GCD）関数のテストを実施します.
基本的なテストケース、エッジケース、パフォーマンステストを含みます.
"""

import os
import sys

import pytest

# NOTE: パスを追加して、テスト対象のモジュールをインポートできるようにする
sys.path.append(
    os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "test")
)

from exercises.test.exercise_copilot import gcd


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (48, 18, 6),  # GCD(48, 18) = 6
        (12, 8, 4),  # GCD(12, 8) = 4
        (17, 13, 1),  # GCD(17, 13) = 1 (互いに素)
        (100, 25, 25),  # GCD(100, 25) = 25
        (35, 49, 7),  # GCD(35, 49) = 7
    ],
)
def test_gcd_basic(a: int, b: int, expected: int) -> None:
    """基本的な最大公約数のテスト.

    Args:
    ----
        a (int): 1つ目の整数
        b (int): 2つ目の整数
        expected (int): 期待される最大公約数

    """
    assert gcd(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        # 負の数
        (-48, 18, 6),  # GCD(-48, 18) = 6 (絶対値を取る)
        (48, -18, 6),  # GCD(48, -18) = 6 (絶対値を取る)
        (-48, -18, 6),  # GCD(-48, -18) = 6 (絶対値を取る)
        # ゼロを含む
        (0, 5, 5),  # GCD(0, 5) = 5
        (5, 0, 5),  # GCD(5, 0) = 5
        (0, 0, 0),  # GCD(0, 0) = 0 (通常は未定義だが、0を返すことが多い)
        # 大きな数
        (1000000, 36, 4),  # GCD(1000000, 36) = 4
    ],
)
def test_gcd_edge_cases(a: int, b: int, expected: int) -> None:
    """最大公約数のエッジケーステスト.

    Args:
    ----
        a (int): 1つ目の整数
        b (int): 2つ目の整数
        expected (int): 期待される最大公約数

    """
    assert gcd(a, b) == expected


def test_gcd_non_integer_first() -> None:
    """整数以外（第1引数）でTypeErrorが発生することをテスト."""
    with pytest.raises(TypeError):
        gcd(3.5, 2)  # type: ignore[arg-type]


def test_gcd_non_integer_second() -> None:
    """整数以外（第2引数）でTypeErrorが発生することをテスト."""
    with pytest.raises(TypeError):
        gcd(10, 2.5)  # type: ignore[arg-type]


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_gcd_fibonacci_performance() -> None:
    """連続したフィボナッチ数でのGCD計算パフォーマンステスト.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_gcd_multiple_calculations() -> None:
    """多数回の最大公約数計算パフォーマンステスト.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass
