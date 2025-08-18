#
# TDD 演習問題 FizzBuzz
#
def fizzbuzz(n: int) -> str:
    """FizzBuzzのロジックを実装する関数."""
    # FizzBuzz判定
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def main() -> None:
    """コマンドライン引数から整数を受け取り、FizzBuzzの結果を出力する."""
    import sys

    if len(sys.argv) < 2:
        print("20桁以内の整数を入力してください")
        return
    arg = sys.argv[1]
    try:
        n = int(arg)
    except ValueError:
        print("20桁以内の整数を入力してください")
        return
    if len(str(abs(n))) > 20:
        print("20桁以内の整数を入力してください")
    else:
        print(fizzbuzz(n))


if __name__ == "__main__":
    main()
