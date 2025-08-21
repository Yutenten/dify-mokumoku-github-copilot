"""素数判定関数のテストモジュール（pytest対応）.

このモジュールでは素数判定機能のテストを実施します.
小さい素数から大きな素数まで様々なケースを確認します.
"""

import os
import sys

import pytest

# NOTE: パスを追加して、テスト対象のモジュールをインポートできるようにする
sys.path.append(
    os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "test")
)

from exercises.test.exercise_copilot import is_prime


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (2, True),  # 最小の素数
        (3, True),  # 素数
        (4, False),  # 合成数
        (7, True),  # 素数
        (9, False),  # 合成数
        (10, False),  # 合成数
        (11, True),  # 素数
        (13, True),  # 素数
        (15, False),  # 合成数
        (17, True),  # 素数
    ],
)
def test_is_prime_basic(n: int, expected: bool) -> None:
    """基本的な素数判定のテスト.

    Args:
    ----
        n (int): 素数かどうか判定したい整数
        expected (bool): 期待される結果（Trueは素数、Falseは素数でない）

    """
    assert is_prime(n) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (997, True),  # 大きめの素数
        (1009, True),  # 千を超える素数
        (10007, True),  # 大きな素数
        (100003, True),  # さらに大きな素数
    ],
)
def test_is_prime_edge_cases(n: int, expected: bool) -> None:
    """素数判定のエッジケーステスト.

    Args:
    ----
        n (int): 素数かどうか判定したい比較的大きな整数
        expected (bool): 期待される結果

    """
    assert is_prime(n) == expected


@pytest.mark.parametrize("n", [1, 0, -1])
def test_is_prime_value_error(n: int) -> None:
    """2未満の数でValueErrorが発生することをテスト.

    Args:
    ----
        n (int): 2未満の整数値

    """
    with pytest.raises(ValueError, match="入力は2以上である必要|2以上の整数を指定"):
        is_prime(n)


def test_is_prime_type_error() -> None:
    """整数以外でTypeErrorが発生することをテスト."""
    with pytest.raises(TypeError):
        is_prime(7.5)  # type: ignore[arg-type]


@pytest.mark.skip(reason="pytest-benchmark is not available")
def test_is_prime_performance() -> None:
    """素数判定のパフォーマンステスト（pytest-benchmark使用）.

    このテストはskipされます。pytest-benchmarkが利用できない場合に対応。
    """
    pass
