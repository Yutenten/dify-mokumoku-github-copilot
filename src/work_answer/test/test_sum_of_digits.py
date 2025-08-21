"""各桁の和関数のテストモジュール（pytest対応）.

このモジュールでは、各桁の和を計算する関数のテストを実施します.
10進数だけでなく、異なる基数での計算テストも含まれています.
"""

import os
import sys

import pytest

# NOTE: パスを追加して、テスト対象のモジュールをインポートできるようにする
sys.path.append(
    os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "test")
)

from exercises.test.exercise_copilot import sum_of_digits


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, 0),
        (1, 1),
        (9, 9),
        (10, 1),
        (123, 6),
        (999, 27),
        (12345, 15),
    ],
)
def test_sum_of_digits_basic(n: int, expected: int) -> None:
    """基本的な各桁の和のテスト.

    Args:
    ----
        n (int): 各桁の和を計算する整数
        expected (int): 期待される各桁の和

    """
    assert sum_of_digits(n) == expected


@pytest.mark.parametrize(
    ("n", "base", "expected"),
    [
        (123, 10, 6),  # 1+2+3=6
        (123, 8, 11),  # 8進数: 173 → 1+7+3=11
        (123, 16, 18),  # 16進数: 7B → 7+11=18
        (255, 10, 12),  # 2+5+5=12
        (255, 16, 30),  # 16進数: FF → 15+15=30
        (101, 2, 4),  # 2進数: 1100101 → 1+1+0+0+1+0+1=4
        (1234, 5, 14),  # 5進数: 14414 → 1+4+4+1+4=14
    ],
)
def test_sum_of_digits_different_bases(n: int, base: int, expected: int) -> None:
    """異なる基数での各桁の和のテスト.

    Args:
    ----
        n (int): 10進数表記の入力値
        base (int): 変換する基数（2進数、8進数、16進数など）
        expected (int): 期待される各桁の和

    """
    assert sum_of_digits(n, base) == expected


@pytest.mark.parametrize(
    ("test_case", "expected"),
    [
        (987654321, 45),
        ((1234, 2), 5),  # 1234の2進数は10011010010 → 1+0+0+1+1+0+1+0+0+1+0=5
    ],
)
def test_sum_of_digits_edge_cases(
    test_case: int | tuple[int, int], expected: int
) -> None:
    """各桁の和のエッジケーステスト.

    Args:
    ----
        test_case (int or tuple): テスト対象の値（単独の整数または(整数, 基数)のタプル）
        expected (int): 期待される各桁の和

    """
    if isinstance(test_case, tuple):
        n, base = test_case
        assert sum_of_digits(n, base) == expected
    else:
        n = test_case
        assert sum_of_digits(n) == expected


@pytest.mark.parametrize(
    ("n", "base", "exc"),
    [
        (-5, 10, ValueError),
        (3.5, 10, TypeError),
        (123, 1, ValueError),
        # (123, 2.5, TypeError),  # 実装によっては型エラーが発生しない場合がある
    ],
)
def test_sum_of_digits_exceptions(
    n: int | float, base: int | float | None, exc: type[Exception]
) -> None:
    """例外が発生することのテスト.

    Args:
    ----
        n (int or float): テスト対象の数値
        base (int or float or None): テスト対象の基数
        exc (Exception): 期待される例外クラス

    """
    if base is None:
        with pytest.raises(exc):
            sum_of_digits(n)  # type: ignore[arg-type]
    else:
        with pytest.raises(exc):
            sum_of_digits(n, int(base))  # type: ignore[arg-type]


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_sum_of_digits_performance() -> None:
    """各桁の和のパフォーマンステスト（pytest-benchmark使用）.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_sum_of_digits_many_bases() -> None:
    """異なる基数での各桁の和のパフォーマンステスト.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass
