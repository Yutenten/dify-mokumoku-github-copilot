# =============================================================================
# 問題2: 税込価格計算 - 実用的な計算
# =============================================================================
"""税込価格計算プログラムの実行方法と説明.

calculate_price_with_tax(1000)  # 1000円の税抜価格を計算 (期待値: 1100)
calculate_price_with_tax(500, 0.08)  # 500円の税抜価格を8%の税率で計算 (期待値: 540)
"""


# 税込価格を計算する関数
def calculate_price_with_tax(price: float | int, tax_rate: float = 0.1) -> int:
    """税込価格を計算する.

    Args:
    ----
        price (int/float): 税抜価格
        tax_rate (float, optional): 消費税率（デフォルト10%）

    Returns:
    -------
        int: 税込価格（銭は切り捨て）

    Examples:
    --------
        >>> calculate_price_with_tax(1000)
        1100
        >>> calculate_price_with_tax(500, 0.08)
        540

    Note:
    ----
        Copilotチャットで相談してみよう:
        「この関数に割引機能も追加して」

    """
    # NOTE: 税額を計算
    tax = price * tax_rate

    # NOTE: 税込価格を計算し、整数に変換（銭は切り捨て）
    total_price = price + tax
    return int(total_price)  # 整数で返す（銭は切り捨て）


print(calculate_price_with_tax(1000))  # 期待値: 1100
