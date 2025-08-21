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
