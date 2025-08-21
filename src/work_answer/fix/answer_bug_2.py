# =============================================================================
# GitHub Copilot /fix演習5-正解版: Index Bounds Errors
# =============================================================================
"""インデックス範囲外エラーに関するバグ修正の解答例.

このモジュールでは、リスト要素へのアクセス時に発生する可能性のある
インデックス範囲外エラー（IndexError）の適切な回避方法を示します.

バグ修正方法:
    - 問題: リストの範囲外にアクセスするとIndexErrorが発生して実行が中断される
    - 解決: アクセス前に範囲チェックを行い、安全にアクセスするよう改善

NOTE: インデックスチェックは、アプリケーションの堅牢性を高め、
      予期せぬエラーでプログラムが停止するのを防ぎます.
"""

# NOTE: テストデータ
test_list = [10, 20, 30]


# ========== 正解版の関数 ==========
def get_safe_element(data_list: list, index: int) -> object | str:
    """安全に要素を取得する関数（正解版）.

    リストへのアクセス前にインデックスの範囲チェックを行うことで、
    範囲外アクセスによるIndexErrorを防ぎます.

    Args:
    ----
        data_list (list): アクセス対象のリスト
        index (int): 取得したい要素のインデックス

    Returns:
    -------
        任意: リストの指定されたインデックスの要素、または
             範囲外の場合は "範囲外" という文字列

    """
    if 0 <= index < len(data_list):  # NOTE: 範囲チェックを実装
        return data_list[index]
    else:
        return "範囲外"


# NOTE: ========== テスト実行 ==========
print("===== 正解版のテスト =====")
print("修正後: 範囲外アクセスでもエラーが発生しない")
print(f"テストリスト: {test_list}")

print("\n正常なアクセス:")
result1 = get_safe_element(test_list, 1)
print(f"インデックス1: {result1}")

print("\n範囲外アクセステスト:")
result2 = get_safe_element(test_list, 5)
print(f"インデックス5: {result2}")

result3 = get_safe_element(test_list, -5)
print(f"インデックス-5: {result3}")

print("\n境界値テスト:")
result4 = get_safe_element(test_list, 0)
print(f"インデックス0: {result4}")
result5 = get_safe_element(test_list, 2)
print(f"インデックス2: {result5}")
result6 = get_safe_element(test_list, 3)
print(f"インデックス3: {result6}")

print("\n空リストのテスト:")
empty_list = []
result7 = get_safe_element(empty_list, 0)
print(f"空リストのインデックス0: {result7}")

print("\n===== 修正のポイント =====")
print("• アクセス前に 0 <= index < len(data_list) で範囲チェック")
print("• 範囲外の場合は適切なデフォルト値を返す")
print("• エラーハンドリングで堅牢なプログラムを作成")
print("• try-except文を使う代替方法もある")
print("• エラーハンドリングで堅牢なプログラムを作成")
print("• try-except文を使う方法もある")
