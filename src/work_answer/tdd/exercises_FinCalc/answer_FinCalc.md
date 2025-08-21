# 演習問題 積み立て投資の複利計算（分割実施）

この課題では積立投資の複利計算を行うプログラムを作成します。
作成するプログラムの要件は以下の通りです。

#### 要件：以下の4つのパラメータを引数として受け取り、積立期間終了後の合計金額を返すプログラムを作成

- 元本（初期預金額）
- 年利率（％表記、小数点も可）
- 積立額（毎年追加する金額）
- 積立期間(年)

※複利計算は年単位で実施します。  
※投資に対する利益は毎年12/31に元本に加算されるものとします。  
※毎年の積立額は12/31に元本に加算されるものとします。  


## Step1 課題（仕様）の洗い出し
最初のステップとして、課題（仕様）の洗い出しをしてください。

## Step1 解答

1. 複利計算の定義と実装
   1. 複利計算の計算ロジックの定義を行う
   2. 定義通りに複利計算を実施する
2. 4つの変数の入力方法を定義する(プログラムに引数として渡す 、 会話形式で入力させる など)
3. 異常値・入力エラーの実装
   1. 以下の４つの変数すべてが入力されない場合、エラーとする
    1. 元本（初期預金額）  
    2. 年利率（％表記、小数点も可）  
    3. 積立額（毎年追加する金額）  
    4. 積立期間(年)  
   2.各変数の型。各変数の入力値が下記以外の場合はエラーとする
      1. 元本は正の整数
      2. 年利率は正の少数
      3. 積立額は正の整数
      4. 積立期間正の整数
   3. 各変数の上限下限。各変数の入力値が下記範囲外の場合はエラーとする
      1. 元本は0以上10,000,000以下であること
      2. 年利率は0以上1未満であること
      3. 積立額は0以上1,000,000以下であること
      4. 積立期間は1以上100以下であること


## Step2 課題（仕様）の１つに対して(1)テストコードの実装、(2)pytest、(3)本番コード実装、(4)再度pytestを実行を行う

最初の実装は以下の課題とする
1. 複利計算の定義と実装
   1. 複利計算の計算ロジックの定義を行う
   2. 定義通りに複利計算を実施する

## Step2解答

### (1)テストコードの実装
```python
from fincalc_step2 import calculate_compound_savings


#
# 計算の正確性
#
def test_compound_manual() -> None:
    """計算の正確性."""
    # 机上計算との比較.
    # (100000 * 1.05) + 50000 = 155000
    # (155000 * 1.05) + 50000 = 212750
    # (212750 * 1.05) + 50000 = 273387.5 -> 273388
    assert calculate_compound_savings(100000, 0.05, 50000, 3) == 273388
```

### (3)本番コードの実装
```python
def calculate_compound_savings(
    principal: int, rate: float, yearly_addition: int, years: int
) -> int:
    """複利積立金額を計算する関数.

    Args:
    ----
        principal (int): 初期預金額（元本）
        rate (float): 年利率（0以上1未満の小数）
        yearly_addition (int): 毎年追加する金額（積立額）
        years (int): 積立期間（年数）

    Returns:
    -------
        int: 積立終了後の合計金額（円, 四捨五入値）

    備考:
        パラメータチェックは本関数の外で実施することを想定

    """
    amount = principal  # 初期元本
    for _i in range(years):  # 年数分繰り返し
        amount = amount * (1 + rate) + yearly_addition  # 複利計算
    return round(amount)  # 四捨五入した金額を返す
```

## Step3 課題（仕様）をすべて実装

### (1)テストコード
```python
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
```


### (2)本番コード

```python
def calculate_compound_savings(
    principal: int, rate: float, yearly_addition: int, years: int
) -> int:
    """複利積立金額を計算する関数.

    Args:
    ----
        principal (int): 初期預金額（元本）
        rate (float): 年利率（0以上1未満の小数）
        yearly_addition (int): 毎年追加する金額（積立額）
        years (int): 積立期間（年数）

    Returns:
    -------
        int: 積立終了後の合計金額（円, 四捨五入値）

    備考:
        パラメータチェックは本関数の外で実施することを想定

    """
    amount = principal  # 初期元本
    for _i in range(years):  # 年数分繰り返し
        amount = amount * (1 + rate) + yearly_addition  # 複利計算
    return round(amount)  # 四捨五入した金額を返す


def main() -> None:
    """標準入力からパラメータを受け取り、複利積立計算を実行・出力するメイン関数.

    各入力値のバリデーションも本関数内で実施.
    """
    try:
        # 元本（初期預金額）の入力・整数変換
        principal = int(
            input("元本（初期預金額）を入力してください（0～10,000,000）: ")
        )
        if principal < 0 or principal > 10_000_000:
            raise ValueError("元本は0以上10,000,000以下の整数で入力してください。")

        # 年利率の入力・小数変換
        rate = float(
            input("年利率（例: 0.05なら5%）を入力してください（0以上1未満）: ")
        )
        if rate < 0 or rate >= 1:
            raise ValueError("年利率は0以上1未満の小数で入力してください。")

        # 毎年追加する金額の入力・整数変換
        yearly_addition = int(
            input("毎年追加する金額(積立額)を入力してください（0～1,000,000）: ")
        )
        if yearly_addition < 0 or yearly_addition > 1_000_000:
            raise ValueError("積立額は0以上1,000,000以下の整数で入力してください。")

        # 積立期間（年）の入力・整数変換
        years = int(input("積立期間（年）を入力してください（1～100）: "))
        if years < 1 or years > 100:
            raise ValueError("積立期間は1以上100以下の整数で入力してください。")

    except ValueError as ve:
        # 入力変換エラーや範囲外値の時のメッセージ表示
        print(f"入力値エラー: {ve}")
        return

    # 計算実行
    total = calculate_compound_savings(principal, rate, yearly_addition, years)

    # 結果表示
    print(f"{years}年後の合計金額は: {total:,}円 となります。")


if __name__ == "__main__":
    main()

```





