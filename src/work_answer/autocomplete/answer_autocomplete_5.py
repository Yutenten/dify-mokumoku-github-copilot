# =============================================================================
# 問題5: 投資計算 - 複利計算
# =============================================================================
"""投資計算プログラムの実行方法と説明.

以下を実行:
   calculate_investment(100000, 0.05, 10)

# 10万円を年利5%で10年運用
calculate_investment(100000, 0.05, 10)  # 期待値: 約162,889円

# 100万円を年利3%で20年運用
calculate_investment(1000000, 0.03, 20)  # 期待値: 約1,806,111円

# 低・中・高リスクの比較
patterns = [
    (100000, 0.03, 10, '低リスク'),
    (100000, 0.05, 10, '中リスク'),
    (100000, 0.08, 10, '高リスク')
]
for principal, rate, years, risk_type in patterns:
    result = calculate_investment(principal, rate, years)
    print(f'{risk_type}({rate*100}%): {principal}円 → {result:,.0f}円')
"""


# 投資の複利計算をする関数
def calculate_investment(principal: float | int, annual_rate: float, years: int) -> int:
    """複利計算で投資結果を算出する.

    Args:
    ----
        principal (int/float): 元本
        annual_rate (float): 年利率（例：0.05 = 5%）
        years (int): 投資期間（年）

    Returns:
    -------
        int: 投資結果（四捨五入して整数値）

    Notes:
    -----
        計算式: 元本 × (1 + 利率)^年数

    Examples:
    --------
        >>> calculate_investment(100000, 0.05, 10)
        162889  # 10万円を年利5%で10年運用
        >>> calculate_investment(1000000, 0.03, 20)
        1806111  # 100万円を年利3%で20年運用

    Note:
    ----
        Copilotチャットで相談してみよう:
        「月々積立の計算も追加して」
        「インフレも考慮した計算にして」
        「リスクを考慮したシミュレーションも欲しい」

    """
    # NOTE: 複利計算の基本公式: 元本 × (1 + 利率)^年数
    result = principal * ((1 + annual_rate) ** years)

    # NOTE: 四捨五入して整数値で返す
    return round(result)  # 四捨五入して整数値で返す


print(calculate_investment(100000, 0.05, 10))  # 期待値: 約162,889円
