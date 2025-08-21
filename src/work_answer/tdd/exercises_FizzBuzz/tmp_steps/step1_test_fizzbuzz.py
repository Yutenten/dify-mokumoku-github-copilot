from step2_fizzbuzz import fizzbuzz


def step1_test_fizzbuzz_fizz() -> None:
    #
    # 正常系のテスト
    #
    """入力値が3の倍数の場合は"Fizz"を返す."""
    assert fizzbuzz(3) == "Fizz"
