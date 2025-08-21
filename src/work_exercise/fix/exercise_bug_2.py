# =============================================================================
# GitHub Copilot /fix演習5-バグ版: Index Bounds Errors
# =============================================================================
"""インデックス範囲外エラーに関するバグ修正演習.

このモジュールでは、リストの範囲外アクセスによって発生するIndexErrorを修正する方法を学びます.
GitHub Copilot Chatの/fixコマンドを使用して、バグを修正する演習です.

バグについて:
    - 問題: リストの範囲外にアクセスするとIndexErrorが発生
    - 結果: IndexError: list index out of range でプログラムが強制終了してしまう
"""

# NOTE: テストデータ
test_list = [10, 20, 30]


# ========== バグのある関数（この関数を選択して /fix してください） ==========
def get_safe_element(data_list: list, index: int) -> object:
    """安全に要素を取得する関数（バグあり）.

    リストの要素にアクセスしますが、インデックスが範囲外かどうかのチェックが
    実装されていないため、範囲外のインデックスを指定するとエラーが発生します.

    Args:
    ----
        data_list (list): アクセス対象のリスト
        index (int): 取得したい要素のインデックス

    Returns:
    -------
        任意: リストの指定されたインデックスの要素

    Raises:
    ------
        IndexError: インデックスがリストの範囲外の場合

    """
    return data_list[index]  # NOTE: バグ: 範囲チェックなしでアクセス


# NOTE: ========== テスト実行 ==========
print("===== バグありバージョンのテスト =====")
print("問題: 範囲外アクセスでIndexErrorが発生する")
print(f"テストリスト: {test_list}")

print("\n正常なアクセス:")
result1 = get_safe_element(test_list, 1)
print(f"インデックス1: {result1}")

print("\n範囲外アクセステスト:")
print("以下で実際にエラーが発生します...")

# NOTE: エラー発生箇所
print("1. インデックス5でアクセス試行:")
result2 = get_safe_element(test_list, 5)  # NOTE: ここでIndexErrorが発生
print(f"インデックス5: {result2}")

print("2. インデックス-5でアクセス試行:")
result3 = get_safe_element(test_list, -5)  # NOTE: ここでもIndexErrorが発生
print(f"インデックス-5: {result3}")

print("3. 空リストでアクセス試行:")
empty_list = []
result4 = get_safe_element(empty_list, 0)  # NOTE: ここでもIndexErrorが発生
print(f"空リストのインデックス0: {result4}")
