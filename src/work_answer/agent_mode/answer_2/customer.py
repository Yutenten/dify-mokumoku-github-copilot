import datetime
from dataclasses import dataclass
from typing import Literal

from config import Product


@dataclass
class Buyer:
    """購入者の詳細情報.

    Parameters
    ----------
    company_name: str
        会社名.
    buyer_name: str
        購入者名.
    address: str
        住所.
    phone_number: int
        電話番号.

    """

    company_name: str
    buyer_name: str
    address: str
    phone_number: int


@dataclass
class Customer:
    """顧客情報クラス.

    Parameters
    ----------
    invoice_id: int
        請求書ID.
    issue_date: datetime.date
        発行日.
    due_date: datetime.date
        支払期日.
    buyer_detail: Buyer
        購入者の詳細情報.
    product_detail: Product
        商品の詳細情報.
    payment_method: Literal["credit_card", "bank_transfer"]
        支払い方法.

    """

    invoice_id: int
    issue_date: datetime.date
    due_date: datetime.date
    buyer_detail: Buyer
    product_details: list[Product]
    payment_method: Literal["credit_card", "bank_transfer"]
