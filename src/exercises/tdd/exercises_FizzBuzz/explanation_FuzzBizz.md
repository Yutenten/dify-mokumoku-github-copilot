# 演習問題 FuzzBizzの解説

## 1. 課題（仕様）の洗い出しを行う

### 回答例

- 正常系
  - 入力値が3の倍数の場合は"Fizz"を返す
  - 入力値が5の倍数の場合は"Buzz"を返す
  - 入力値が15の倍数の場合は"FizzBuzz"を返す
  - 入力値が3の倍数でも5の倍数でも無いときは入力値そのものを返す
- 境界値
  - 入力値が0の場合は"FizzBuzz"を返す
  - 入力値が負の値でも(1)と同様の判定を行う
  - 入力値が20桁の正の整数、20桁の負の整数の場合でも(1)と同様の判定を行う
- 異常系
  - 入力値が整数以外の場合には"整数を入力してください”というメッセージを表示する
  - 入力値が20桁以上の整数の場合には"20桁以内で数字を入力してください”というメッセージを表示する
  - 入力値がNULLの場合は、"20桁以内の整数を入力してください”というメッセージを表示する


## 2. 洗い出した課題の中から一つを選び、ユニットテストを作成

### 回答例 「入力値が3の倍数の場合は"Fizz"を返す」に対するユニットテスト

```python
from fizzbuzz import fizzbuzz

def test_sample_fizzbuzz_fizz() -> None:
    #
    # 正常系のテスト
    #
    """入力値が3の倍数の場合は"Fizz"を返す."""
    assert fizzbuzz(3) == "Fizz"

```

## 3. 作成したテストに対して pytestを実行する / 4.本番コードがまだ実装されていないため、テストは失敗（赤）となる  

### 回答例 テストを実行してエラーが出ることを確認
```bash
(ai-native-development-nri) root@codespaces-37f05a:/workspaces/ai-native-training/src/exercises/tdd/exercises_FizzBuzz# pytest step1_test_fizzbuzz.py 
============================================================================================ test session starts ============================================================================================
platform linux -- Python 3.12.9, pytest-8.2.0, pluggy-1.6.0
rootdir: /workspaces/ai-native-training
configfile: pyproject.toml
collected 0 items / 1 error                                                                                                                                                                                 

================================================================================================== ERRORS ===================================================================================================
_______________________________________________________________ ERROR collecting src/exercises/tdd/exercises_FizzBuzz/step1_test_fizzbuzz.py ________________________________________________________________
ImportError while importing test module '/workspaces/ai-native-training/src/exercises/tdd/exercises_FizzBuzz/step1_test_fizzbuzz.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/root/.rye/py/cpython@3.12.9/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
step1_test_fizzbuzz.py:1: in <module>
    from step2_fizzbuzz import fizzbuzz
E   ModuleNotFoundError: No module named 'step2_fizzbuzz'
========================================================================================== short test summary info ==========================================================================================
ERROR step1_test_fizzbuzz.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
============================================================================================= 1 error in 0.07s ==============================================================================================
```

## 5. テストが通るように、本番コードの実装をおこなう

### 回答例 本番コードの実装

```python
#
# TDD 演習問題 FizzBuzz
#
def fizzbuzz(n: int) -> str:
    """FizzBuzzのロジックを実装する関数."""
    if n % 3 == 0:
        return "Fizz"
    return str(n)
```

## 6. もう一度pytestを実行する  / 7. テストが成功（緑）となることを確認  
### 回答例
```bash
(ai-native-development-nri) root@codespaces-37f05a:/workspaces/ai-native-training/src/exercises/tdd/exercises_FizzBuzz# pytest step1_test_fizzbuzz.py 
============================================================================================ test session starts ============================================================================================
platform linux -- Python 3.12.9, pytest-8.2.0, pluggy-1.6.0
rootdir: /workspaces/ai-native-training
configfile: pyproject.toml
collected 0 items                                                                                                                                                                                           

=========================================================================================== no tests ran in 0.01s ===========================================================================================
(ai-native-development-nri) root@codespaces-37f05a:/workspaces/ai-native-training/src/exercises/tdd/exercises_FizzBuzz# 
```

## 8.必要に応じて、コードのリファクタリングを検討・実施する 

リファクタリングは2つ目以降の課題の実装時に実施します。

## 9.このサイクルをすべての課題（仕様）に対して繰り返す  

### 最終的なテストコードの例
```python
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


```

### 最終的なFizzBizzの実装例
```python
#
# TDD 演習問題 FizzBuzz
#
def fizzbuzz(n: int) -> str:
    """FizzBuzzのロジックを実装する関数."""
    # FizzBuzz判定
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def main() -> None:
    """コマンドライン引数から整数を受け取り、FizzBuzzの結果を出力する."""
    import sys

    if len(sys.argv) < 2:
        print("20桁以内の整数を入力してください")
        return
    arg = sys.argv[1]
    try:
        n = int(arg)
    except ValueError:
        print("20桁以内の整数を入力してください")
        return
    if len(str(abs(n))) > 20:
        print("20桁以内の整数を入力してください")
    else:
        print(fizzbuzz(n))


if __name__ == "__main__":
    main()

```
