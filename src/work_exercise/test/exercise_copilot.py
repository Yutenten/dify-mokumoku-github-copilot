# =============================================================================
# GitHub Copilot /tests演習
# =============================================================================
"""GitHub Copilotを使用してPythonの基本的な数学関数を実装する演習."""

from functools import lru_cache


@lru_cache(maxsize=128)
def factorial(n: int) -> int:
    """整数の階乗を計算する関数（キャッシュ最適化付き）.

    Args:
    ----
        n (int): 階乗を計算したい非負整数

    Returns:
    -------
        int: n! (nの階乗)の値

    Raises:
    ------
        ValueError: 負の数が入力された場合
        TypeError: 整数以外が入力された場合

    Examples:
    --------
        >>> factorial(5)
        120
        >>> factorial(0)
        1
        >>> factorial(20)
        2432902008176640000

    """
    if not isinstance(n, int):
        raise TypeError("入力は整数である必要があります")
    if n < 0:
        raise ValueError("入力は0以上である必要があります")

    # NOTE: 再帰ではなくループで計算（再帰深度制限を回避）
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(number: int) -> bool:
    """数値が素数かどうかを判定する関数.

    Args:
    ----
        number (int): 判定したい整数

    Returns:
    -------
        bool: 素数であればTrue、そうでなければFalse

    Raises:
    ------
        ValueError: 2未満の数が入力された場合
        TypeError: 整数以外が入力された場合

    Examples:
    --------
        >>> is_prime(7)
        True
        >>> is_prime(10)
        False
        >>> is_prime(997)  # 997は素数
        True

    """
    if not isinstance(number, int):
        raise TypeError("入力は整数である必要があります")
    if number < 2:
        raise ValueError("入力は2以上である必要があります")

    # NOTE: 2と3は素数
    if number <= 3:
        return True

    # NOTE: 2と3で割り切れる数は素数でない
    if number % 2 == 0 or number % 3 == 0:
        return False

    # NOTE: 6k±1の形で割り切れるかチェック
    i = 5
    while i * i <= number:
        if number % i == 0 or number % (i + 2) == 0:
            return False
        i += 6

    return True


def fibonacci(n: int) -> int:
    """フィボナッチ数列のn番目の値を計算する関数.

    Args:
    ----
        n (int): 計算したいフィボナッチ数列の位置（0から開始）

    Returns:
    -------
        int: フィボナッチ数列のn番目の値

    Raises:
    ------
        ValueError: 負の数が入力された場合
        TypeError: 整数以外が入力された場合

    Examples:
    --------
        >>> fibonacci(0)
        0
        >>> fibonacci(1)
        1
        >>> fibonacci(6)
        8
        >>> fibonacci(10)
        55

    """
    if not isinstance(n, int):
        raise TypeError("入力は整数である必要があります")
    if n < 0:
        raise ValueError("入力は0以上である必要があります")

    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def gcd(a: int, b: int) -> int:
    """2つの整数の最大公約数（GCD）を計算する関数.

    ユークリッドの互除法を使用

    Args:
    ----
        a (int): 1つ目の整数
        b (int): 2つ目の整数

    Returns:
    -------
        int: 最大公約数

    Raises:
    ------
        TypeError: 整数以外が入力された場合

    Examples:
    --------
        >>> gcd(48, 18)
        6
        >>> gcd(17, 13)
        1
        >>> gcd(-48, 18)
        6

    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("入力は整数である必要があります")

    # NOTE: 負の数でも動作するように絶対値を取る
    a, b = abs(a), abs(b)

    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """2つの整数の最小公倍数（LCM）を計算する関数.

    LCM(a, b) = |a * b| / GCD(a, b)

    Args:
    ----
        a (int): 1つ目の整数
        b (int): 2つ目の整数

    Returns:
    -------
        int: 最小公倍数

    Raises:
    ------
        TypeError: 整数以外が入力された場合
        ValueError: 両方の入力が0の場合

    Examples:
    --------
        >>> lcm(12, 18)
        36
        >>> lcm(17, 13)
        221

    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("入力は整数である必要があります")

    if a == 0 and b == 0:
        raise ValueError("両方の入力が0の場合、最小公倍数は定義されません")

    return abs(a * b) // gcd(a, b) if a and b else 0


def prime_factors(n: int) -> list[int]:
    """整数の素因数分解を行う関数.

    Args:
    ----
        n (int): 素因数分解したい正の整数

    Returns:
    -------
        list: 素因数のリスト（昇順）

    Raises:
    ------
        TypeError: 整数以外が入力された場合
        ValueError: 1未満の数が入力された場合

    Examples:
    --------
        >>> prime_factors(100)
        [2, 2, 5, 5]
        >>> prime_factors(17)
        [17]
        >>> prime_factors(60)
        [2, 2, 3, 5]
        >>> prime_factors(1)
        [1]

    """
    if not isinstance(n, int):
        raise TypeError("入力は整数である必要があります")
    if n < 1:
        raise ValueError("入力は1以上である必要があります")

    # 特殊ケース：1の素因数分解は[1]として扱う
    if n == 1:
        return [1]

    factors = []

    # NOTE: 2による約数を抽出
    while n % 2 == 0:
        factors.append(2)
        n //= 2

    # NOTE: 3以上の奇数で試し割り
    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 2

    # NOTE: 最後に残った数が1より大きければ、それも素因数
    if n > 1:
        factors.append(n)

    return factors


def sum_of_digits(n: int, base: int = 10) -> int:
    """数値の各桁の和を計算する関数.

    Args:
    ----
        n (int): 各桁の和を計算したい整数
        base (int, optional): 基数（デフォルトは10進数）

    Returns:
    -------
        int: 各桁の和

    Raises:
    ------
        TypeError: 整数以外が入力された場合
        ValueError: 負の数または基数が2未満の場合

    Examples:
    --------
        >>> sum_of_digits(123)
        6
        >>> sum_of_digits(255, 16)  # 16進数の FF
        30

    """
    if not isinstance(n, int) or not isinstance(base, int):
        raise TypeError("入力は整数である必要があります")
    if n < 0:
        raise ValueError("入力は0以上である必要があります")
    if base < 2:
        raise ValueError("基数は2以上である必要があります")

    if n == 0:
        return 0

    total = 0
    while n > 0:
        total += n % base
        n //= base

    return total
