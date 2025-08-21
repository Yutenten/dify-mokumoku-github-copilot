# =============================================================================
# GitHub Copilot /fix演習6-修正版: Late Binding Closures
# =============================================================================
from functools import partial
from typing import Callable, List

"""遅延バインディング(Late Binding Closure)に関するバグ修正の解答例.

このモジュールでは、Pythonのクロージャにおける変数の遅延バインディング問題に対する
複数の解決方法を示します.このバグはループ内でラムダ関数を作成する際によく発生し、
全てのラムダ関数がループの最終値を参照してしまう問題です.

バグ修正方法:
    - 問題: ループ内でlambda関数を作ると、すべてがループの最後の値を参照してしまう
    - 解決: デフォルト引数を使用してループ変数の値を即座にキャプチャする
    
NOTE: Pythonの遅延バインディング問題は、クロージャが変数の値ではなく変数への参照を
      保持することによって起こります.この問題は特にループ内でlambda関数や内部関数を
      定義する際に注意が必要です.
"""


# ========== 修正された関数 ==========
def create_multipliers() -> List[Callable[[int], int]]:
    """乗算関数のリストを作成する関数（修正版）.

    デフォルト引数を使用してループ変数の値を即座にキャプチャする方法で修正した
    関数です.各lambda関数が独自の乗数値を持ち、正しく動作します.

    Returns
    -------
        list[Callable]: 0倍、1倍、2倍を行う関数のリスト

    NOTE: デフォルト引数を使って値をキャプチャするのは、遅延バインディングの
          問題を解決するPythonの一般的なイディオムです

    """
    functions = []
    for i in range(3):
        # NOTE: デフォルト引数でiの値を即座にキャプチャ
        functions.append(lambda x, multiplier=i: x * multiplier)
    return functions


# ========== 別解1: リスト内包表記を使用 ==========
def create_multipliers_v2() -> List[Callable[[int], int]]:
    """リスト内包表記を使用した修正版.

    リスト内包表記でも同様にデフォルト引数を使い、より簡潔に記述します.

    Returns
    -------
        list[Callable]: 0倍、1倍、2倍を行う関数のリスト

    """
    return [lambda x, m=i: x * m for i in range(3)]


# ========== 別解2: 通常の関数を使用 ==========
def create_multipliers_v3() -> List[Callable[[int], int]]:
    """通常の関数を使用した修正版.

    クロージャを作成する関数をループの外に定義し、そのスコープ内で
    ループ変数をキャプチャします.こちらはデフォルト引数を使わない方法です.

    Returns
    -------
        list[Callable]: 0倍、1倍、2倍を行う関数のリスト

    """

    def make_multiplier(n: int) -> Callable[[int], int]:
        """特定の数を乗算する関数を返す内部関数.

        Args:
        ----
            n (int): 乗算に使用する数値

        Returns:
        -------
            Callable: 引数に n を乗算する関数

        """
        return lambda x: x * n

    return [make_multiplier(i) for i in range(3)]


# ========== 別解3: functools.partialを使用 ==========
def multiply(x: int, multiplier: int) -> int:
    """汎用乗算関数.

    Args:
    ----
        x: 乗算される値
        multiplier: 乗数

    Returns:
    -------
        Any: x と multiplier の積

    """
    return x * multiplier


def create_multipliers_v4() -> List[Callable[[int], int]]:
    """functools.partialを使用した修正版.

    functools.partialを使って部分適用関数を作成する方法です.
    関数型プログラミングの手法を活用した解法です.

    Returns
    -------
        list[Callable]: 0倍、1倍、2倍を行う関数のリスト

    NOTE: partial関数は指定したパラメータを固定した新しい関数オブジェクトを返します

    """
    return [partial(multiply, multiplier=i) for i in range(3)]


# NOTE: ========== テスト実行 ==========
print("===== 修正版のテスト =====")
print("解決: 各関数が正しい値を保持するようになった")

# メイン修正版のテスト
multipliers = create_multipliers()
print("\n--- メイン修正版（デフォルト引数） ---")
print("期待: 0倍、1倍、2倍の関数")
print("実際:")
print(f"0番目の関数で5を処理: {multipliers[0](5)} (期待: 0)")
print(f"1番目の関数で5を処理: {multipliers[1](5)} (期待: 5)")
print(f"2番目の関数で5を処理: {multipliers[2](5)} (期待: 10)")

# 別解のテスト
print("\n--- 別解1（リスト内包表記） ---")
multipliers_v2 = create_multipliers_v2()
test_value = 3
for index, func in enumerate(multipliers_v2):
    result = func(test_value)
    expected = test_value * index
    print(f"{index}番目の関数: {result} (期待: {expected})")

print("\n--- 別解2（通常の関数） ---")
multipliers_v3 = create_multipliers_v3()
for index, func in enumerate(multipliers_v3):
    result = func(test_value)
    expected = test_value * index
    print(f"{index}番目の関数: {result} (期待: {expected})")

print("\n--- 別解3（functools.partial） ---")
multipliers_v4 = create_multipliers_v4()
for index, func in enumerate(multipliers_v4):
    result = func(test_value)
    expected = test_value * index
    print(f"{index}番目の関数: {result} (期待: {expected})")

print("\n===== 修正のポイント =====")
print("• デフォルト引数を使用することで、ループ変数の「値」を即座にキャプチャ")
print("• lambda x, multiplier=i: x * multiplier の形式")
print("• multiplier=i により、iの現在の値がデフォルト引数として保存される")
print("• 各lambda関数が独自のmultiplier値を持つようになる")

print("\n===== 他の解決方法 =====")
print("1. デフォルト引数（推奨）: 最もシンプルで直感的")
print("2. リスト内包表記: 同じ効果をより簡潔に")
print("3. 通常の関数: 可読性が高く、複雑な処理に適している")
print("4. functools.partial: 関数型プログラミングのアプローチ")

print("\n===== Late Binding Closuresとは =====")
print("• Python の lambda や関数内関数は「遅延バインディング」")
print("• 変数の値ではなく、変数への参照をキャプチャする")
print("• 実行時に参照先の変数の現在の値を取得する")
print("• これが原因で、ループ内で作った関数が予期しない動作をする")
