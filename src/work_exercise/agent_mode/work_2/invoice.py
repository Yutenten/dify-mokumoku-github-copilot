from abc import ABC, abstractmethod
from typing import Literal, Optional

from config import DiscountCampaign
from customer import Customer
from discount import Discount
from tax_calculator import SalesTax
from utils import Util


class PriceBase(ABC):
    """価格に関する抽象基底クラス."""

    def __init__(self, total_prices: list[float]) -> None:
        """コンストラクタ.

        Parameters
        ----------
        total_prices: list[float]
            金額のリスト（各プロダクトの合計金額）.

        """
        self.total_prices = total_prices

    @abstractmethod
    async def calculate_total(self) -> int | float:
        """合計金額を計算する.

        Returns
        -------
        total_price: int | float
            合計金額.

        """
        pass


class PaymentPrice(PriceBase):
    """支払い金額クラス."""

    def __init__(self, total_prices: list[float]) -> None:
        """コンストラクタ.

        Parameters
        ----------
        total_prices: list[float]
            金額のリスト（各プロダクトの合計金額）.

        """
        self.util = Util()
        self.total_prices = total_prices

    async def calculate_total(self) -> int:
        """税込の合計金額を計算する.

        Returns
        -------
        rounded_total_price: int
            税込の合計金額（小数点以下切り捨て）.

        """
        total_price: float = sum(self.total_prices)
        rounded_total_price: int = await self.util.round_down(total_price)

        return rounded_total_price


class SalesTaxPrice(PriceBase):
    """消費税金額クラス."""

    def __init__(self, total_prices: list[float]) -> None:
        """コンストラクタ.

        Parameters
        ----------
        total_prices: list[float]
            金額のリスト（各プロダクトの合計金額）.

        """
        self.total_prices = total_prices

    async def calculate_total(self) -> float:
        """消費税の合計金額を計算する.

        Returns
        -------
        total_sales_tax: float
            消費税の合計金額.

        """
        total_sales_tax: float = sum(self.total_prices)

        return total_sales_tax


class Invoice:
    """請求書クラス."""

    def __init__(self, tax_rate: float) -> None:
        """コンストラクタ.

        Parameters
        ----------
        tax_rate: float
            消費税率.

        """
        self.sales_tax = SalesTax(tax_rate)
        self.util = Util()

    async def calculate(
        self,
        customer: Customer,
        discount_campaigns: Optional[list[DiscountCampaign]] = None,
        target: Literal["price_include_tax", "sales_tax"] = "price_include_tax",
    ) -> int | float:
        """請求書の金額を計算する.

        Parameters
        ----------
        customer: Customer
            顧客情報.
        discount_campaigns: Optional[list[DiscountCampaign]]
            割引キャンペーンのリスト（Noneの場合は割引キャンペーンなし）.
        target: Literal["price_include_tax", "sales_tax"]
            "price_include_tax":  消費税込みの計算結果を返す,
            "sales_tax":          消費税のみの計算結果を返す.

        Returns
        -------
        total_price: int | float
            最終的な合計金額.

        """
        discount = Discount(customer, discount_campaigns)
        prices: list[float] = []

        # 請求書に記載されいてるそれぞれの商品に対する処理
        for product_detail in customer.product_details:
            # 割引を適用する
            discounted_price: float = await discount.calculate_discounted_price(
                product_detail
            )

            match target:
                case "price_include_tax":
                    price: float = await self.sales_tax.calculate_price_include_tax(
                        discounted_price
                    )
                case "sales_tax":
                    price: float = await self.sales_tax.calculate_sales_tax(
                        discounted_price
                    )

            prices.append(price)

        # 合計金額を計算する
        price_interface = {
            "price_include_tax": PaymentPrice,
            "sales_tax": SalesTaxPrice,
        }
        total_price: int | float = await price_interface[target](
            prices
        ).calculate_total()

        return total_price
