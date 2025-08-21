# =============================================================================
# GitHub Copilot /fix演習1
# =============================================================================
"""Mutable Default Argumentsに関するバグ修正演習.

このモジュールでは、Pythonの関数デフォルト引数に可変オブジェクトを使用したときに
発生する問題について学びます.
"""


def add_to_list(item: str, target_list: list[str] | None = None) -> list:
    """リストに要素を追加する関数（バグあり）.

    Args:
    ----
        item: リストに追加する要素
        target_list: 要素を追加する対象のリスト（デフォルトは空リスト）

    Returns:
    -------
        list: 要素が追加されたリスト

    NOTE: この関数には、Pythonのデフォルト引数に関するバグが含まれています

    """
    if target_list is None:
        target_list = []
    target_list.append(item)
    return target_list


# ========== テスト実行 ==========
print("===== バグありバージョンのテスト =====")
print("問題: 同じリストオブジェクトが使い回されてしまう")
list1 = add_to_list("A")
print(f"1回目の呼び出し: {list1}")
list2 = add_to_list("B")
print(f"2回目の呼び出し: {list2}")
print("期待: ['B'] だが実際: ['A', 'B'] になってしまう")
