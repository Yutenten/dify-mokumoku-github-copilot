class Util:
    """小数点処理や端数調整を実施するクラス."""

    async def round_down(self, price: float) -> int:
        """小数点以下を切り捨てる.

        Parameters
        ----------
        price: float
            金額.

        Returns
        -------
        round_down_price: int
            小数点以下を切り捨てた金額.

        """
        round_down_price = int(price // 1)

        return round_down_price
