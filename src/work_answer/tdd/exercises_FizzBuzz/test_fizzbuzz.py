import sys

import pytest
from fizzbuzz import fizzbuzz, main

# TDD 演習問題 FizzBuzzのテストコード
# 正常系・境界値と異常系のテストの呼び出し方法が異なるため、関数を分けて実装
# - 正常系と境界値はfizzbuzz.pyのfizzbizz関数を呼び出してテストを実行
# - 異常系はfizzbuzz.pyのmain関数を呼び出してテストを実行（引数チェックをmain関数で行ているため）


#
# 正常系・境界値テスト
#


def test_fizzbuzz_returns_fizz_for_multiple_of_3() -> None:
    """入力値が3の倍数の場合は'Fizz'を返す."""
    assert fizzbuzz(3) == "Fizz"


def test_fizzbuzz_returns_buzz_for_multiple_of_5() -> None:
    """入力値が5の倍数の場合は'Buzz'を返す."""
    assert fizzbuzz(5) == "Buzz"


def test_fizzbuzz_returns_fizzbuzz_for_multiple_of_15() -> None:
    """入力値が15の倍数の場合は'FizzBuzz'を返す."""
    assert fizzbuzz(15) == "FizzBuzz"


def test_fizzbuzz_returns_str_number_for_non_fizzbuzz() -> None:
    """3, 5いずれの倍数でも無い場合は数値を文字列で返す."""
    assert fizzbuzz(1) == "1"


def test_fizzbuzz_returns_fizzbuzz_for_zero() -> None:
    """入力値が0の場合（3,5,15の倍数），'FizzBuzz'を返す."""
    assert fizzbuzz(0) == "FizzBuzz"


def test_fizzbuzz_returns_fizz_for_negative_multiple_of_3() -> None:
    """負の整数かつ3の倍数の場合は'Fizz'を返す."""
    assert fizzbuzz(-3) == "Fizz"


def test_fizzbuzz_returns_buzz_for_negative_multiple_of_5() -> None:
    """負の整数かつ5の倍数の場合は'Buzz'を返す."""
    assert fizzbuzz(-5) == "Buzz"


def test_fizzbuzz_returns_fizzbuzz_for_negative_multiple_of_15() -> None:
    """負の整数かつ15の倍数の場合は'FizzBuzz'を返す."""
    assert fizzbuzz(-15) == "FizzBuzz"


def test_fizzbuzz_returns_str_for_negative_non_fizzbuzz() -> None:
    """負の整数だが3,5どちらの倍数でもない時は数値を文字列で返す."""
    assert fizzbuzz(-1) == "-1"


def test_fizzbuzz_returns_fizz_for_large_positive_multiple_of_3() -> None:
    """20桁の正の整数（3の倍数）の場合は'Fizz'を返す."""
    assert fizzbuzz(10000000000000000002) == "Fizz"


def test_fizzbuzz_returns_fizz_for_large_negative_multiple_of_3() -> None:
    """20桁の負の整数（3の倍数）の場合は'Fizz'を返す."""
    assert fizzbuzz(-10000000000000000002) == "Fizz"


def test_fizzbuzz_returns_buzz_for_large_positive_multiple_of_5() -> None:
    """20桁の正の整数（5の倍数）の場合は'Buzz'を返す."""
    assert fizzbuzz(10000000000000000000) == "Buzz"


def test_fizzbuzz_returns_buzz_for_large_negative_multiple_of_5() -> None:
    """20桁の負の整数（5の倍数）の場合は'Buzz'を返す."""
    assert fizzbuzz(-10000000000000000000) == "Buzz"


def test_fizzbuzz_returns_fizzbuzz_for_large_positive_multiple_of_15() -> None:
    """20桁の正の整数（15の倍数）の場合は'FizzBuzz'を返す."""
    assert fizzbuzz(15000000000000000000) == "FizzBuzz"


def test_fizzbuzz_returns_fizzbuzz_for_large_negative_multiple_of_15() -> None:
    """20桁の負の整数（15の倍数）の場合は'FizzBuzz'を返す."""
    assert fizzbuzz(-15000000000000000000) == "FizzBuzz"


#
# 異常系テスト
#


def test_main_returns_error_for_string(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    """入力値が文字列の場合 '20桁以内の整数を入力してください' を返す."""
    monkeypatch.setattr(sys, "argv", ["fizzbuzz.py", "abc"])
    main()
    out, err = capfd.readouterr()
    assert out.strip() == "20桁以内の整数を入力してください"


def test_main_returns_error_for_float(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    """入力値が小数の場合 '20桁以内の整数を入力してください' を返す."""
    monkeypatch.setattr(sys, "argv", ["fizzbuzz.py", "3.14"])
    main()
    out, err = capfd.readouterr()
    assert out.strip() == "20桁以内の整数を入力してください"


def test_main_returns_error_for_list(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    """入力値がリスト（[]）の場合 '20桁以内の整数を入力してください' を返す."""
    monkeypatch.setattr(sys, "argv", ["fizzbuzz.py", "[1, 2, 3]"])
    main()
    out, err = capfd.readouterr()
    assert out.strip() == "20桁以内の整数を入力してください"


def test_main_returns_error_for_large_positive_over_20_digits(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    """21桁以上の正の整数の場合 '20桁以内の整数を入力してください' を返す."""
    monkeypatch.setattr(sys, "argv", ["fizzbuzz.py", "1000000000000000000001"])
    main()
    out, err = capfd.readouterr()
    assert out.strip() == "20桁以内の整数を入力してください"


def test_main_returns_error_for_large_negative_over_20_digits(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    """21桁以上の負の整数の場合 '20桁以内の整数を入力してください' を返す."""
    monkeypatch.setattr(sys, "argv", ["fizzbuzz.py", "-1000000000000000000001"])
    main()
    out, err = capfd.readouterr()
    assert out.strip() == "20桁以内の整数を入力してください"


def test_main_returns_error_for_no_argument(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    """引数未指定（None）の場合 '20桁以内の整数を入力してください' を返す."""
    monkeypatch.setattr(sys, "argv", ["fizzbuzz.py"])
    main()
    out, err = capfd.readouterr()
    assert out.strip() == "20桁以内の整数を入力してください"
