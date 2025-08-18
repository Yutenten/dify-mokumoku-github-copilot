import asyncio
import inspect
from typing import Literal

from case import CustomerCase, DiscountCampaignCase
from config import DiscountCampaign, SalesTaxRate
from customer import Customer
from invoice import Invoice


class Message:
    """メッセージクラス."""

    async def add_color(self, message: str, color: Literal["red", "green"]) -> str:
        """メッセージに色をつける.

        Parameters
        ----------
        message: str
            メッセージ.
        color: Literal["red", "green"]
            色の指定（"red" または "green"）.

        Returns
        -------
        message: str
            色をつけたメッセージ.

        """
        match color:
            case "red":
                message = f"\033[31m{message}\033[0m"
            case "green":
                message = f"\033[32m{message}\033[0m"

        return message

    async def output_message(
        self, calced_price: int | float, true_price: int | float, example_name: str
    ) -> bool:
        """計算結果を出力する.

        Parameters
        ----------
        calced_price: int | float
            計算された価格.
        true_price: int | float
            想定される価格.
        example_name: str
            実行例の名前（ex: Example 1）.

        Returns
        -------
        result: bool
            成功した場合はTrue, 失敗した場合はFalse.

        """
        try:  # 成功
            assert calced_price == true_price
            ok_message = await self.add_color("OK!", color="green")
            message = f"{example_name}. Total Price: {calced_price:,} yen. {ok_message}"
            print(message, end="\n\n")

            return True
        except AssertionError:  # 失敗
            bad_message = await self.add_color(
                f"But got {calced_price:,} yen.", color="red"
            )
            message = f"{example_name}. Actually total price is {true_price:,} yen. {bad_message}"
            print(message, end="\n\n")

            return False


class Example:
    """実行例クラス."""

    def __init__(self) -> None:
        """コンストラクタ."""
        _sales_tax = SalesTaxRate()
        self.invoice = Invoice(_sales_tax.jpn)
        self.customer_case = CustomerCase()
        self.message_option = Message()

        self.success_cnt = 0  # 成功した実行例のカウント

    async def example_1(self) -> None:
        """実行例1."""
        customer_case_1: Customer = self.customer_case.customer_1
        discount_campaigns_1: list[DiscountCampaign] = (
            DiscountCampaignCase.discount_campaign_1
        )
        total_price: int | float = await self.invoice.calculate(
            customer_case_1, discount_campaigns_1, target="price_include_tax"
        )

        # 想定している結果であるかを確認する
        true_price = 5_940
        result: bool = await self.message_option.output_message(
            total_price, true_price, example_name="Example 1"
        )
        self.success_cnt += result

    async def example_2(self) -> None:
        """実行例2."""
        customer_case_2 = self.customer_case.customer_2
        discount_campaigns_2: list[DiscountCampaign] = (
            DiscountCampaignCase.discount_campaign_2
        )
        total_price: int | float = await self.invoice.calculate(
            customer_case_2, discount_campaigns_2, target="price_include_tax"
        )

        # 想定している結果であるかを確認する
        true_price = 15_785
        result: bool = await self.message_option.output_message(
            total_price, true_price, example_name="Example 2"
        )
        self.success_cnt += result

    async def example_3(self) -> None:
        """実行例3."""
        customer_case_3 = self.customer_case.customer_3
        discount_campaigns_3: list[DiscountCampaign] = (
            DiscountCampaignCase.discount_campaign_3
        )
        total_price: int | float = await self.invoice.calculate(
            customer_case_3, discount_campaigns_3, target="price_include_tax"
        )

        # 想定している結果であるかを確認する
        true_price = 149_325
        result: bool = await self.message_option.output_message(
            total_price, true_price, example_name="Example 3"
        )
        self.success_cnt += result

    async def example_4(self) -> None:
        """実行例4."""
        customer_case_4 = self.customer_case.customer_4
        total_price: int | float = await self.invoice.calculate(
            customer_case_4, None, target="price_include_tax"
        )

        # 想定している結果であるかを確認する
        true_price = 1_397
        result: bool = await self.message_option.output_message(
            total_price, true_price, example_name="Example 4"
        )
        self.success_cnt += result


async def main() -> None:
    """メイン."""
    examples = Example()
    message = Message()

    # 実行例の総数を取得する
    total = (
        len(inspect.getmembers(Example, predicate=inspect.isfunction)) - 1
    )  # __init__()を除くため-1する

    # 用意した例を実行する
    for method_tuple in inspect.getmembers(Example, predicate=inspect.isfunction):
        method_name: str = method_tuple[0]
        if method_name == "__init__":
            continue

        method = getattr(examples, method_name)
        await method()

    success_cnt: int = examples.success_cnt
    if success_cnt == total:
        result_message: str = await message.add_color(
            f"{success_cnt} / {total}", color="green"
        )
    else:
        result_message: str = await message.add_color(
            f"{success_cnt} / {total}", color="red"
        )

    print(f"Success: {result_message}.")


if __name__ == "__main__":
    asyncio.run(main())
