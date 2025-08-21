"""階乗関数のテストモジュール（pytest対応）.

ターミナルで以下を実行してテストを実行:
    python -m pytest test_factorial.py
    pytest test_factorial.py
"""

import os
import sys

import pytest

# NOTE: パスを追加して、テスト対象のモジュールをインポートできるようにする
sys.path.append(
    os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "test")
)

from exercises.test.exercise_copilot import factorial


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, 1),  # 0! = 1
        (1, 1),  # 1! = 1
        (5, 120),  # 5! = 120
        (10, 3628800),  # 10! = 3628800
    ],
)
def test_factorial_basic(n: int, expected: int) -> None:
    """基本的な階乗計算のテスト.

    Args:
    ----
        n (int): 階乗を計算する数値
        expected (int): 期待される計算結果

    """
    assert factorial(n) == expected


def test_factorial_edge_case_large() -> None:
    """階乗計算のエッジケース（大きな値）のテスト."""
    n = 20
    expected = 2432902008176640000
    assert factorial(n) == expected


def test_factorial_negative() -> None:
    """負の数でValueErrorが発生することをテスト."""
    with pytest.raises(
        ValueError, match="入力は0以上|負の値|negative|must be non-negative"
    ):
        factorial(-1)


def test_factorial_non_integer() -> None:
    """整数以外でTypeErrorが発生することをテスト."""
    with pytest.raises(TypeError):
        factorial(3.5)


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_factorial_performance() -> None:
    """階乗計算のパフォーマンステスト（pytest-benchmark使用）.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass
