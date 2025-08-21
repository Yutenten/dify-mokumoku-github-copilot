# 平均を算出する関数
def average(args: list[float]) -> float:
    """リスト内の数値の平均値を計算して返す関数.

    Parameters
    ----------
    args : list[float]
        平均を計算する数値のリスト.

    Returns
    -------
    float
        入力リストの平均値. 空リストの場合は0を返す.

    """
    if not args:
        return 0
    return sum(args) / len(args)
