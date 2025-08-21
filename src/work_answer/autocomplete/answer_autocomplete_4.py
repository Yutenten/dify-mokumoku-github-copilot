# =============================================================================
# 問題4: 家計簿計算 - リストを使った計算
# =============================================================================
"""家計簿計算プログラムの実行方法と説明.

以下を実行:
   expenses = {
       "食費": 50000,
       "光熱費": 15000,
       "娯楽費": 30000
   }
   analyze_expenses(expenses, 200000)

# 基本的な家計簿分析
expenses = {
    "食費": 50000,
    "光熱費": 15000,
    "娯楽費": 30000,
    "交通費": 20000
}
analyze_expenses(expenses, 200000)

# 別のデータセットでのテスト
expenses2 = {
    "食費": 70000,
    "住居費": 80000,
    "通信費": 10000
}
analyze_expenses(expenses2, 180000)
"""


# 家計簿を分析する関数
def analyze_expenses(
    expenses_dict: dict[str, int | float], income: float | int
) -> dict[str, float | int | dict[str, float] | str]:
    """家計簿を分析して収支を計算する.

    Args:
    ----
        expenses_dict (dict): {'費目': 金額} の形式で支出を表す辞書
        income (int/float): 収入額

    Returns:
    -------
        dict: 分析結果の辞書（収入、総支出、収支、支出割合、費目割合、状態）

    Notes:
    -----
        状態は以下の基準で判定します：
        - 赤字: 収支がマイナスの場合
        - 注意: 支出が収入の80%を超える場合
        - 健全: それ以外

    Examples:
    --------
        >>> expenses = {"食費": 50000, "光熱費": 15000, "娯楽費": 30000}
        >>> analyze_expenses(expenses, 200000)
        {'収入': 200000, '総支出': 95000, '収支': 105000, '支出割合': 47.5, ...}

    Note:
    ----
        Copilotチャットで相談してみよう:
        「支出の割合も計算して」
        「節約アドバイスも出して」
        「グラフ表示機能も追加したい」

    """
    # NOTE: 総支出を計算
    total_expenses = sum(expenses_dict.values())

    # NOTE: 収支を計算
    balance = income - total_expenses

    # NOTE: 収入に対する支出の割合を計算
    expense_ratio = (total_expenses / income) * 100

    # NOTE: 費目ごとの割合を計算
    category_percentages = {}
    for category, amount in expenses_dict.items():
        percentage = (amount / total_expenses) * 100
        category_percentages[category] = percentage

    # NOTE: 財務状態を判定
    if balance < 0:
        status = "赤字"
    elif expense_ratio > 80:
        status = "注意"
    else:
        status = "健全"

    # NOTE: 分析結果を辞書として返す
    result = {
        "収入": income,
        "総支出": total_expenses,
        "収支": balance,
        "支出割合": expense_ratio,
        "費目割合": category_percentages,
        "状態": status,
    }

    return result


print(
    analyze_expenses(
        {"食費": 50000, "光熱費": 15000, "娯楽費": 30000, "交通費": 20000}, 200000
    )
)
