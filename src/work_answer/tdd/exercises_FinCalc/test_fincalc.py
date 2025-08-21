from typing import List

import pytest
from fincalc import calculate_compound_savings, main


#
# 計算の正確性
# calculate_compound_savings関数に対してテスト実施
#
def test_compound_manual() -> None:
    """計算の正確性."""
    # 机上計算との比較.
    # (100000 * 1.05) + 50000 = 155000
    # (155000 * 1.05) + 50000 = 212750
    # (212750 * 1.05) + 50000 = 273387.5 -> 273388
    assert calculate_compound_savings(100000, 0.05, 50000, 3) == 273388


def test_zero_principal() -> None:
    """元本ゼロで積立のみ."""
    assert calculate_compound_savings(0, 0.04, 10000, 5) == 54163


def test_zero_rate() -> None:
    """年利ゼロ."""
    assert calculate_compound_savings(500000, 0, 50000, 3) == 650000


def test_zero_addition() -> None:
    """積立額ゼロ."""
    assert calculate_compound_savings(100000, 0.1, 0, 2) == 121000


def test_one_year() -> None:
    """期間1年."""
    assert calculate_compound_savings(100000, 0.05, 30000, 1) == 135000


#
# 入力異常系（各値欠損や型違い・範囲外）
# Main関数に対してテスト実施
#


# 入力パラメータと期待される結果のリスト作成
@pytest.mark.parametrize(
    ("inputs", "expect"),
    [
        (["", "0.05", "50000", "10"], "入力値エラー"),
        (["100000", "", "50000", "10"], "入力値エラー"),
        (["100000", "0.05", "", "10"], "入力値エラー"),
        (["100000", "0.05", "50000", ""], "入力値エラー"),
        (["abc", "0.05", "50000", "3"], "入力値エラー"),
        (["100000", "abc", "50000", "3"], "入力値エラー"),
        (["100000", "0.05", "abc", "3"], "入力値エラー"),
        (["100000", "0.05", "50000", "abc"], "入力値エラー"),
        (
            ["-100", "0.05", "50000", "8"],
            "元本は0以上10,000,000以下の整数で入力してください",
        ),
        (
            ["10000001", "0.05", "50000", "8"],
            "元本は0以上10,000,000以下の整数で入力してください",
        ),
        (
            ["100000", "-0.01", "50000", "4"],
            "年利率は0以上1未満の小数で入力してください",
        ),
        (["100000", "1", "50000", "4"], "年利率は0以上1未満の小数で入力してください"),
        (
            ["100000", "0.05", "-1", "4"],
            "積立額は0以上1,000,000以下の整数で入力してください",
        ),
        (
            ["100000", "0.05", "1000001", "4"],
            "積立額は0以上1,000,000以下の整数で入力してください",
        ),
        (
            ["100000", "0.05", "50000", "0"],
            "積立期間は1以上100以下の整数で入力してください",
        ),
        (
            ["100000", "0.05", "50000", "101"],
            "積立期間は1以上100以下の整数で入力してください",
        ),
    ],
)
def test_main_errors(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    inputs: List[str],
    expect: str,
) -> None:
    """main関数のテスト."""
    iterator = iter(inputs)
    monkeypatch.setattr("builtins.input", lambda _: next(iterator))
    main()
    captured = capsys.readouterr()
    assert expect in captured.out
