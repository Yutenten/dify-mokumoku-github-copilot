from abc import ABC, abstractmethod


class SalesTaxBase(ABC):
    """消費税の抽象基底クラス."""

    def __init__(self, sales_tax_rate: float) -> None:
        """コンストラクタ.

        Parameters
        ----------
        sales_tax_rate: float
            消費税率.

        """
        self.sales_tax_rate = sales_tax_rate

    @abstractmethod
    async def calculate_sales_tax(self, price: float) -> float:
        """消費税を計算する.

        Parameters
        ----------
        price: float
            金額.

        Returns
        -------
        calced_sales_tax: float
            消費税の金額.

        """
        pass

    @abstractmethod
    async def calculate_price_include_tax(self, price: float) -> float:
        """消費税込みの価格を計算する.

        Parameters
        ----------
        price: float
            金額.

        Returns
        -------
        price_include_tax: float
            消費税込みの金額.

        """
        pass


class SalesTax(SalesTaxBase):
    """消費税クラス."""

    def __init__(self, sales_tax_rate: float) -> None:
        """コンストラクタ.

        Parameters
        ----------
        sales_tax_rate: float
            消費税率.

        """
        self.sales_tax_rate = sales_tax_rate

    async def calculate_sales_tax(self, price: float) -> float:
        """消費税を計算する.

        Parameters
        ----------
        price: float
            金額.

        Returns
        -------
        calced_sales_tax: float
            消費税の金額.

        """
        calced_sales_tax: float = price * self.sales_tax_rate

        return calced_sales_tax

    async def calculate_price_include_tax(self, price: float) -> float:
        """消費税込みの価格を計算する.

        Parameters
        ----------
        price: float
            金額.

        Returns
        -------
        price_include_tax: float
            消費税込みの金額.

        """
        calced_sales_tax: float = await self.calculate_sales_tax(price)
        price_include_tax: float = price + calced_sales_tax

        return price_include_tax
