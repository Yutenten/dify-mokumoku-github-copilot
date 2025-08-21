"""フィボナッチ数列関数のテストモジュール（pytest対応）.

このモジュールはフィボナッチ数列関数のテストケースを提供します.
様々な入力値に対する基本テスト、エッジケースおよびパフォーマンステストを含みます.
"""

import os
import sys

import pytest

# NOTE: パスを追加して、テスト対象のモジュールをインポートできるようにする
sys.path.append(
    os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "test")
)

# 例: from exercises.test.exercise_copilot import fibonacci
from exercises.test.exercise_copilot import fibonacci


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, 0),  # F(0) = 0
        (1, 1),  # F(1) = 1
        (2, 1),  # F(2) = 1
        (3, 2),  # F(3) = 2
        (4, 3),  # F(4) = 3
        (5, 5),  # F(5) = 5
        (6, 8),  # F(6) = 8
        (7, 13),  # F(7) = 13
        (8, 21),  # F(8) = 21
        (9, 34),  # F(9) = 34
        (10, 55),  # F(10) = 55
    ],
)
def test_fibonacci_basic(n: int, expected: int) -> None:
    """基本的なフィボナッチ数列のテスト.

    Args:
    ----
        n (int): フィボナッチ数列の位置（0から開始）
        expected (int): 期待される計算結果

    """
    assert fibonacci(n) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (15, 610),  # F(15) = 610
        (20, 6765),  # F(20) = 6765
        (30, 832040),  # F(30) = 832,040
        (35, 9227465),  # F(35) = 9,227,465
    ],
)
def test_fibonacci_edge_cases(n: int, expected: int) -> None:
    """フィボナッチ数列のエッジケーステスト.

    Args:
    ----
        n (int): テスト対象のフィボナッチ数列位置
        expected (int): 期待される計算結果

    """
    assert fibonacci(n) == expected


def test_fibonacci_negative() -> None:
    """負の数でValueErrorが発生することをテスト."""
    with pytest.raises(
        ValueError,
        match="入力は0以上|負の値は許可されていません|negative values are not allowed|must be non-negative",
    ):
        fibonacci(-1)


def test_fibonacci_non_integer() -> None:
    """整数以外でTypeErrorが発生することをテスト."""
    with pytest.raises(TypeError):
        fibonacci(3.5)  # type: ignore[arg-type]


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_fibonacci_performance_large() -> None:
    """大きな値のフィボナッチ数列のパフォーマンステスト.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_fibonacci_sequence_performance() -> None:
    """連続したフィボナッチ数列計算のパフォーマンステスト.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass
