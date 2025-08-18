import datetime
from dataclasses import dataclass
from typing import Literal


@dataclass
class SalesTaxRate:
    """消費税率.

    jpn: float
        日本の消費税率.

    """

    jpn: float = 0.1  # 10%


@dataclass
class DiscountRate:
    """割引率.

    jpn: float
        割引率.

    """

    jpn: float = 0.05  # 5%


@dataclass
class DiscountThreshold:
    """割引の閾値.

    jpn_yen: int
        日本価格での割引適用の閾値金額（単位：円）

    """

    jpn_yen: int = 10_000


@dataclass
class DiscountCampaign:
    """割引キャンペーン.

    product_name: str
        対象商品名.
    term: tuple[datetime.date, datetime.date]
        割引期間（開始日, 終了日）.

    """

    product_name: str
    term: tuple[datetime.date, datetime.date]


@dataclass
class ProductStatus:
    """商品設定.

    Parameters
    ----------
    product_name: Literal["商品A", "商品B", "商品C", "商品D"]
        商品名.
    unit_price_yen: int
        単価（日本円）.

    """

    product_name: Literal["商品A", "商品B", "商品C", "商品D"]
    unit_price_yen: int


@dataclass
class Product:
    """商品の詳細情報.

    Parameters
    ----------
    product_status: ProductStatus
        商品設定.
    quantity: int
        個数.

    """

    product_status: ProductStatus
    quantity: int
