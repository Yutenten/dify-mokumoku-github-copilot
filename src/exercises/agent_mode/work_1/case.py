import datetime
from dataclasses import dataclass

from config import DiscountCampaign, ProductStatus
from customer import Buyer, Customer, Product


@dataclass
class ProductCase:
    """商品一覧.

    product_a: ProductStatus
        商品Aの設定.
    product_b: ProductStatus
        商品Bの設定.
    product_c: ProductStatus
        商品Cの設定.
    product_d: ProductStatus
        商品Dの設定.

    """

    product_a = ProductStatus(product_name="商品A", unit_price_yen=3)
    product_b = ProductStatus(product_name="商品B", unit_price_yen=17)
    product_c = ProductStatus(product_name="商品C", unit_price_yen=107)
    product_d = ProductStatus(product_name="商品D", unit_price_yen=1420)


@dataclass
class CustomerCase:
    """顧客ケース."""

    customer_1 = Customer(
        invoice_id=1,
        issue_date=datetime.date(2026, 7, 1),
        due_date=datetime.date(2026, 7, 31),
        buyer_detail=Buyer(
            company_name="田中商事",
            buyer_name="田中　太郎",
            address="東京都千代田区1-1-1",
            phone_number=1234567890,
        ),
        product_details=[
            Product(product_status=ProductCase.product_a, quantity=1_000),
            Product(product_status=ProductCase.product_b, quantity=150),
        ],
        payment_method="credit_card",
    )

    customer_2 = Customer(
        invoice_id=2,
        issue_date=datetime.date(2026, 8, 1),
        due_date=datetime.date(2026, 8, 31),
        buyer_detail=Buyer(
            company_name="佐藤株式会社",
            buyer_name="佐藤　花子",
            address="東京都新宿区2-2-2",
            phone_number=9876543210,
        ),
        product_details=[
            Product(product_status=ProductCase.product_a, quantity=3_000),
            Product(product_status=ProductCase.product_c, quantity=50),
        ],
        payment_method="bank_transfer",
    )

    customer_3 = Customer(
        invoice_id=3,
        issue_date=datetime.date(2026, 8, 1),
        due_date=datetime.date(2026, 8, 31),
        buyer_detail=Buyer(
            company_name="鈴木商店",
            buyer_name="鈴木　一郎",
            address="東京都中央区3-3-3",
            phone_number=11223344556,
        ),
        product_details=[
            Product(product_status=ProductCase.product_b, quantity=50),
            Product(product_status=ProductCase.product_d, quantity=100),
        ],
        payment_method="credit_card",
    )

    customer_4 = Customer(
        invoice_id=4,
        issue_date=datetime.date(2026, 8, 1),
        due_date=datetime.date(2026, 8, 31),
        buyer_detail=Buyer(
            company_name="山田商事",
            buyer_name="山田　次郎",
            address="東京都港区4-4-4",
            phone_number=11122233344,
        ),
        product_details=[
            Product(product_status=ProductCase.product_a, quantity=10),
            Product(product_status=ProductCase.product_b, quantity=10),
            Product(product_status=ProductCase.product_c, quantity=10),
        ],
        payment_method="bank_transfer",
    )


@dataclass
class DiscountCampaignCase:
    """割引キャンペーンのケース."""

    discount_campaign_1 = [
        DiscountCampaign(
            product_name="商品A",
            term=(datetime.date(2026, 7, 1), datetime.date(2026, 7, 31)),
        )
    ]

    discount_campaign_2 = [
        DiscountCampaign(
            product_name="商品B",
            term=(datetime.date(2026, 8, 1), datetime.date(2026, 8, 31)),
        )
    ]

    discount_campaign_3 = [
        DiscountCampaign(
            product_name="商品C",
            term=(datetime.date(2026, 8, 1), datetime.date(2026, 8, 31)),
        ),
        DiscountCampaign(
            product_name="商品D",
            term=(datetime.date(2026, 8, 1), datetime.date(2026, 8, 31)),
        ),
    ]
