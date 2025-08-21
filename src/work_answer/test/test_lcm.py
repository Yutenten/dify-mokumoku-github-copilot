"""最小公倍数関数のテストモジュール（pytest対応）.

このモジュールでは、最小公倍数（LCM）計算関数のテストを実施します.
異なる入力値に対する振る舞いのチェックやエラーケースのテストが含まれます.
"""

import os
import sys

import pytest

# NOTE: パスを追加して、テスト対象のモジュールをインポートできるようにする
sys.path.append(
    os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "test")
)

from exercises.test.exercise_copilot import lcm


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (12, 18, 36),  # LCM(12, 18) = 36
        (4, 6, 12),  # LCM(4, 6) = 12
        (17, 13, 221),  # LCM(17, 13) = 221 (互いに素)
        (10, 25, 50),  # LCM(10, 25) = 50
        (8, 12, 24),  # LCM(8, 12) = 24
    ],
)
def test_lcm_basic(a: int, b: int, expected: int) -> None:
    """基本的な最小公倍数のテスト.

    Args:
    ----
        a (int): 1つ目の整数
        b (int): 2つ目の整数
        expected (int): 期待される最小公倍数

    """
    assert lcm(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (-12, 18, 36),  # LCM(-12, 18) = 36 (絶対値を取る)
        (12, -18, 36),  # LCM(12, -18) = 36 (絶対値を取る)
        (-12, -18, 36),  # LCM(-12, -18) = 36 (絶対値を取る)
        (0, 5, 0),  # LCM(0, 5) = 0
        (5, 0, 0),  # LCM(5, 0) = 0
        (360, 240, 720),  # LCM(360, 240) = 720
    ],
)
def test_lcm_edge_cases(a: int, b: int, expected: int) -> None:
    """最小公倍数のエッジケーステスト.

    Args:
    ----
        a (int): 1つ目の整数（正負の値や大きな数を含む）
        b (int): 2つ目の整数（正負の値や大きな数を含む）
        expected (int): 期待される最小公倍数

    """
    assert lcm(a, b) == expected


def test_lcm_both_zero() -> None:
    """両方ゼロでValueErrorが発生することをテスト."""
    with pytest.raises(
        ValueError, match="両方の入力が0の場合|both arguments are zero|両方.*ゼロ"
    ):
        lcm(0, 0)


@pytest.mark.parametrize(
    ("a", "b"),
    [
        (3.5, 2),
        (10, 2.5),
    ],
)
def test_lcm_type_error(a: float | int, b: float | int) -> None:
    """整数以外でTypeErrorが発生することをテスト.

    Args:
    ----
        a (float or int): 1つ目のテスト値
        b (float or int): 2つ目のテスト値

    """
    with pytest.raises(TypeError):
        lcm(a, b)  # type: ignore[arg-type]


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_lcm_performance_large() -> None:
    """大きな素数での最小公倍数計算パフォーマンステスト.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_lcm_multiple_calculations() -> None:
    """多数回の最小公倍数計算パフォーマンステスト.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass
