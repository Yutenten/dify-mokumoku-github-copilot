#
# TDD 演習問題 FizzBuzz
#
def fizzbuzz(n: int) -> str:
    """FizzBuzzのロジックを実装する関数."""
    if n % 3 == 0:
        return "Fizz"
    return str(n)
