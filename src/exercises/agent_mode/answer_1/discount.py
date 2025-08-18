import datetime
from typing import Optional

from config import DiscountCampaign, DiscountRate, DiscountThreshold
from customer import Customer, Product


class Discount:
    """割引クラス."""

    def __init__(
        self, customer: Customer, discount_campaigns: Optional[list[DiscountCampaign]]
    ) -> None:
        """コンストラクタ.

        Parameters
        ----------
        customer: Customer
            顧客情報.
        discount_campaigns: Optional[list[DiscountCampaign]]
            割引キャンペーンのリスト（Noneの場合は割引なし）.

        """
        _discount_threshold = DiscountThreshold()
        _discount_rate = DiscountRate()

        self.threshold: int = _discount_threshold.jpn_yen
        self.discount_rate: float = _discount_rate.jpn
        self.customer = customer
        self.discount_campaigns = discount_campaigns

    async def _is_discounted_product(self, product_detail: Product) -> bool:
        """割引キャンペーン対象であるかを判定する.

        Parameters
        ----------
        product_detail: Product
            プロダクトの詳細情報.

        Returns
        -------
        is_discounted_product: bool
            割引キャンペーン対象ならTrue, それ以外はFalse.

        """
        # 割引キャンペーンがない場合は割引なし
        if self.discount_campaigns is None:
            return False

        # 請求書に記載されいている商品情報
        product_name: str = product_detail.product_status.product_name
        issue_date: datetime.date = self.customer.issue_date

        for discount_campaign in self.discount_campaigns:
            # 割引キャンペーンの情報を取得
            discounted_product_name: str = discount_campaign.product_name
            _discount_term: tuple[datetime.date, datetime.date] = discount_campaign.term
            campaign_begin: datetime.date = _discount_term[0]
            campaign_end: datetime.date = _discount_term[1]

            # 対象商品かつ割引期間内であれば割引対象
            is_target_product = product_name == discounted_product_name
            include_in_term = campaign_begin <= issue_date <= campaign_end
            if is_target_product and include_in_term:
                return True

        return False

    async def __calculate_total_price(self, product_detail: Product) -> int:
        """合計金額を計算する.

        Parameters
        ----------
        product_detail: Product
            プロダクトの詳細情報.

        """
        _unit_price_yen: int = product_detail.product_status.unit_price_yen
        _quantity: int = product_detail.quantity
        total_price: int = _quantity * _unit_price_yen  # 個数 x 単価

        return total_price

    async def _is_price_over_threshold(self, total_price: int) -> bool:
        """金額が閾値を超えているかを判定する.

        Parameters
        ----------
        total_price: int
            合計金額.

        Returns
        -------
        is_over_threshold: bool
            閾値を超えている場合はTrue, それ以外はFalse.

        """
        if total_price >= self.threshold:
            return True

        return False

    async def _apply(self, total_price: float) -> float:
        """割引を適用する.

        Parameters
        ----------
        total_price: float
            合計金額.

        Returns
        -------
        discounted_price: float
            割引後の金額.

        """
        discounted_price: float = total_price * (1 - self.discount_rate)

        return discounted_price

    async def calculate_discounted_price(self, product_detail: Product) -> float:
        """割引後の金額を計算する（割引がない場合はそのままの金額）.

        Parameters
        ----------
        product_detail: Product
            プロダクトの詳細情報.

        Returns
        -------
        discount_price: float
            割引後の金額.

        """
        total_price = await self.__calculate_total_price(product_detail)

        is_over_threshold: bool = await self._is_price_over_threshold(total_price)
        if is_over_threshold:
            total_price: float = await self._apply(total_price)

            return total_price

        # 割引対象であれば適用する
        is_discounted_product: bool = await self._is_discounted_product(product_detail)
        if is_discounted_product:
            total_price: float = await self._apply(total_price)

            return total_price

        # 割引対象でなければそのままの金額を返す
        return total_price
