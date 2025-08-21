# =============================================================================
# GitHub Copilot /fix演習1-正解版: Mutable Default Arguments
# =============================================================================
"""Mutable Default Argumentsに関するバグ修正の解答例.

このモジュールでは、Pythonの関数デフォルト引数に可変オブジェクトを使用したときの
問題の解決方法を示します.

バグ修正方法:
    - 問題: 関数のデフォルト引数にリストを使うと、同じオブジェクトが使い回される
    - 解決: target_list=None にして、関数内で None チェックして新しいリスト作成

NOTE: Pythonの関数デフォルト引数は関数定義時に一度だけ評価されるため、
      ミュータブルなオブジェクトを使うと意図しない動作になる可能性があります.
"""


# ========== 正解版の関数 ==========
def add_to_list(item: str, target_list: list | None = None) -> list:
    """リストに要素を追加する関数（正解版）.

    毎回新しいリストが作成されるように修正された関数です.
    デフォルト引数にNoneを使い、関数内で新しいリストを作成します.

    Args:
    ----
        item: リストに追加する要素
        target_list: 要素を追加する対象のリスト（デフォルトはNone）

    Returns:
    -------
        list: 要素が追加されたリスト


    NOTE: デフォルト引数にNoneを使うのはPythonでの一般的なベストプラクティスです

    """
    if target_list is None:
        target_list = []  # NOTE: 毎回新しいリストを作成
    target_list.append(item)
    return target_list


# NOTE: ========== テスト実行 ==========
print("===== 正解版のテスト =====")
list1 = add_to_list("A")
print(f"1回目の呼び出し: {list1}")
list2 = add_to_list("B")
print(f"2回目の呼び出し: {list2}")
print("\n===== 修正のポイント =====")
print("• デフォルト引数に None を使用")
print("• 関数内で None かどうかをチェック")
print("• None の場合は新しい空リストを作成")
print("• これにより毎回関数呼び出し時に新しいリストインスタンスが使われる")
