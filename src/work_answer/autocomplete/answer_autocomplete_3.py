# 標準ライブラリのインポート
from datetime import date

# =============================================================================
# 問題3: 年齢計算 - 日付計算
# =============================================================================
"""年齢計算プログラムの実行方法と説明.

# 特定の誕生日で年齢を計算
birth = date(1990, 5, 15)
calculate_age(birth)  # 現在の日付に基づいて年齢を計算

# 今日から20年前生まれの人の年齢
today = date.today()
birth_20y_ago = date(today.year - 20, today.month, today.day)
calculate_age(birth_20y_ago)  # 期待値: 20
"""


# 誕生日から年齢を計算する関数
def calculate_age(birth_date: date) -> int:
    """誕生日から現在の年齢を計算する.

    Args:
    ----
        birth_date (datetime.date): 誕生日を表すdateオブジェクト

    Returns:
    -------
        int: 現在の年齢

    Notes:
    -----
        誕生日が来ていない場合は、前年の年齢を返します.

    Examples:
    --------
        >>> from datetime import date
        >>> calculate_age(date(1990, 5, 15))
        # 現在の日付に基づいた年齢が返される

    Note:
    ----
        Copilotチャットで相談してみよう:
        「何日生きているかも計算して」
        「次の誕生日まで何日かも表示して」

    """
    # NOTE: 現在の日付を取得
    today = date.today()
    age = today.year - birth_date.year

    # NOTE: 誕生日が来ていない場合は1引く（月日の比較）
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age


print(calculate_age(date(1990, 5, 15)))  # 期待値: 現在の年齢
