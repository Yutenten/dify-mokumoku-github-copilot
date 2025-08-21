# =============================================================================
# GitHub Copilot /fix演習6-バグ版: Late Binding Closures
# =============================================================================
from typing import Callable

"""遅延バインディング(Late Binding Closure)に関するバグ修正演習.

このモジュールでは、Pythonのクロージャにおける変数の遅延バインディングの問題と
その修正方法について学びます.ループ内でラムダ関数を作成する際によく発生する問題です.

バグについて:
    - 問題: ループ内でlambda関数を作ると、すべてがループの最後の値を参照してしまう
    - 結果: 0倍、1倍、2倍の関数を作ったつもりが、すべて2倍になってしまう
    - 原因: 「遅延バインディング」と呼ばれるPythonの挙動
"""


# ========== バグのある関数（この関数を選択して /fix してください） ==========
def create_multipliers() -> list[Callable[[int], int]]:
    """乗算関数のリストを作成する関数（バグあり）.

    0倍、1倍、2倍の乗算を行う関数のリストを作成しますが、
    Pythonの遅延バインディングにより意図した動作にならない問題があります.

    Returns
    -------
        list: 乗算関数のリスト

    NOTE: この関数には、ループ内のラムダ式における変数参照の問題があります

    """
    functions = []
    for i in range(3):
        functions.append(lambda x, i=i: x * i)  # 修正: iをデフォルト引数で束縛
    return functions


# NOTE: ========== テスト実行 ==========
print("===== バグありバージョンのテスト =====")
print("問題: すべての関数が同じ値（最後のループの値）を使ってしまう")

multipliers = create_multipliers()
print("期待: 0倍、1倍、2倍の関数")
print("実際:")
print(f"0番目の関数で5を処理: {multipliers[0](5)} (期待: 0)")
print(f"1番目の関数で5を処理: {multipliers[1](5)} (期待: 5)")
print(f"2番目の関数で5を処理: {multipliers[2](5)} (期待: 10)")
print("結果: すべて10になってしまう（すべてi=2を参照）")

print("\n===== より分かりやすいテスト =====")
test_value = 3
print(f"テスト値: {test_value}")
for index, func in enumerate(multipliers):
    result = func(test_value)
    expected = test_value * index
    print(f"{index}番目の関数: {result} (期待: {expected})")

print("\n===== なぜこうなるのか =====")
# NOTE: 遅延バインディングの説明
print("• ループ変数 i は同じメモリ位置を参照")
print("• lambda関数は i の「値」ではなく「参照」をキャプチャ")
print("• ループ終了時、i は最後の値（2）になっている")
print("• すべてのlambda関数がその最後の値を参照してしまう")
