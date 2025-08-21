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


def main() -> None:
    """標準入力からパラメータを受け取り、複利積立計算を実行・出力するメイン関数.

    各入力値のバリデーションも本関数内で実施
    """
    try:
        # 元本（初期預金額）の入力・整数変換
        principal = int(
            input("元本（初期預金額）を入力してください（0～10,000,000）: ")
        )
        if principal < 0 or principal > 10_000_000:
            raise ValueError("元本は0以上10,000,000以下の整数で入力してください。")

        # 年利率の入力・小数変換
        rate = float(
            input("年利率（例: 0.05なら5%）を入力してください（0以上1未満）: ")
        )
        if rate < 0 or rate >= 1:
            raise ValueError("年利率は0以上1未満の小数で入力してください。")

        # 毎年追加する金額の入力・整数変換
        yearly_addition = int(
            input("毎年追加する金額(積立額)を入力してください（0～1,000,000）: ")
        )
        if yearly_addition < 0 or yearly_addition > 1_000_000:
            raise ValueError("積立額は0以上1,000,000以下の整数で入力してください。")

        # 積立期間（年）の入力・整数変換
        years = int(input("積立期間（年）を入力してください（1～100）: "))
        if years < 1 or years > 100:
            raise ValueError("積立期間は1以上100以下の整数で入力してください。")

    except ValueError as ve:
        # 入力変換エラーや範囲外値の時のメッセージ表示
        print(f"入力値エラー: {ve}")
        return

    # 計算実行
    total = calculate_compound_savings(principal, rate, yearly_addition, years)

    # 結果表示
    print(f"{years}年後の合計金額は: {total:,}円 となります。")


if __name__ == "__main__":
    main()
