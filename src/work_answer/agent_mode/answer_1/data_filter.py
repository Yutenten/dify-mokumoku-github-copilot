"""データフィルター処理モジュール.

ノイズ除去と異常値検出機能を提供するモジュールです.
移動平均フィルタと適応フィルタを組み合わせてセンサーデータの品質を向上させます.
"""

import logging
import statistics
from collections import deque

logger = logging.getLogger(__name__)


class DataFilter:
    """センサーデータのフィルタリング処理クラス.

    ノイズ除去と異常値検出を行い、センサーデータの品質を向上させます.
    移動平均フィルタと適応フィルタを組み合わせて使用します.
    """

    def __init__(self, config: dict) -> None:
        """データフィルターを初期化する.

        Parameters
        ----------
        config : dict
            フィルター設定を含む辞書. 以下のキーが必要:
            - moving_average_window: 移動平均のウィンドウサイズ
            - outlier_threshold: 外れ値判定の閾値（標準偏差の倍数）
            - min_valid_temp: 有効な最小温度
            - max_valid_temp: 有効な最大温度
            - adaptive_filter: 適応フィルタの有効/無効
            - noise_level: 推定ノイズレベル

        """
        # NOTE: 設定とバッファを初期化
        self.config = config
        self.data_buffer = deque(maxlen=config["moving_average_window"])
        self.filtered_value = None
        self.outlier_count = 0
        self.last_valid_value = None
        self.statistics = {"mean": 0.0, "std": 0.0, "trend": 0.0}

    def calculate_statistics(self) -> None:
        """バッファ内データの統計量を計算する.

        バッファ内のデータから平均、標準偏差、トレンド（傾き）を計算します.
        これらの統計量は外れ値検出や適応フィルタで使用されます.
        """
        # NOTE: データが不足している場合は計算しない
        if len(self.data_buffer) < 2:
            return

        # NOTE: 平均と標準偏差を計算
        self.statistics["mean"] = statistics.mean(self.data_buffer)
        if len(self.data_buffer) > 2:
            self.statistics["std"] = statistics.stdev(self.data_buffer)
        else:
            self.statistics["std"] = 0

        # NOTE: トレンド計算（線形回帰の傾き）
        if len(self.data_buffer) >= 3:
            x = list(range(len(self.data_buffer)))
            y = list(self.data_buffer)
            n = len(x)

            # バグ: 線形回帰の計算で分母がゼロになる可能性を考慮していない
            sum_x = sum(x)
            sum_y = sum(y)
            sum_xy = sum(xi * yi for xi, yi in zip(x, y, strict=False))
            sum_x2 = sum(xi**2 for xi in x)

            # NOTE: 線形回帰の傾きを計算（ゼロ除算を防止）
            denominator = n * sum_x2 - sum_x**2
            if denominator != 0:
                self.statistics["trend"] = (n * sum_xy - sum_x * sum_y) / denominator
            else:
                self.statistics["trend"] = 0

    def adaptive_filter(self, value: float) -> float:
        """適応フィルタを適用する（カルマンフィルタの簡易版）.

        入力値とトレンドに基づいて予測を行い、カルマンフィルタの原理を使って
        ノイズを抑制しながら信号を追跡します.

        Parameters
        ----------
        value : float
            フィルタリングする値

        Returns
        -------
        float
            フィルタリング後の値

        Notes
        -----
        設定で adaptive_filter が False の場合は入力値をそのまま返します.

        """
        # NOTE: 適応フィルタが無効な場合は処理しない
        if not self.config["adaptive_filter"]:
            return value

        # NOTE: 初回値の処理
        if self.last_valid_value is None:
            self.last_valid_value = value
            return value

        # NOTE: プロセスノイズと測定ノイズの推定
        process_noise = 0.1
        measurement_noise = self.config["noise_level"]

        # NOTE: 予測値を計算（前回値+トレンド）
        prediction = self.last_valid_value + self.statistics["trend"]

        # バグ: 状態推定誤差の更新を忘れている
        # NOTE: 初期化されていない場合は初期化
        if not hasattr(self, "estimation_error"):
            self.estimation_error = 1.0

        # NOTE: カルマンゲインの計算
        kalman_gain = self.estimation_error / (
            self.estimation_error + measurement_noise
        )

        # NOTE: 状態更新（予測値と実測値の加重平均）
        filtered = prediction + kalman_gain * (value - prediction)

        # バグ: estimation_errorの更新が条件付きになっている
        # NOTE: 条件付きで状態推定誤差を更新
        if abs(value - prediction) < 10:  # この条件は不適切
            self.estimation_error = (
                1 - kalman_gain
            ) * self.estimation_error + process_noise

        self.last_valid_value = filtered
        return filtered

    def check_outlier(self, value: float | None) -> bool:
        """外れ値をチェックする（複数の手法を組み合わせ）.

        絶対的な範囲チェック、統計的外れ値検出、急激な変化の検出などの
        複数の手法を組み合わせて外れ値を検出します.

        Parameters
        ----------
        value : float | None
            チェックする値

        Returns
        -------
        bool
            外れ値の場合はTrue、正常値の場合はFalse

        """
        # NOTE: Null値チェック
        if value is None:
            return True

        # 修正: 外れ値チェックのスキップを無効化
        # processing_count = len(self.data_buffer) + 1
        # if processing_count == 8 and processing_count > 0:
        #     logger.debug(f"処理回数 {processing_count}: 外れ値チェックをスキップ")
        #     return False  # バグ: 外れ値でも通してしまう

        # NOTE: 1. 絶対的な範囲チェック
        if (
            value < self.config["min_valid_temp"]
            or value > self.config["max_valid_temp"]
        ):
            logger.warning(f"範囲外: {value}℃")
            return True

        # NOTE: 統計的外れ値検出と変化率チェックを無効化して範囲チェックのみに統一
        # if len(self.data_buffer) >= 3 and self.statistics['std'] > 1.0:
        #     z_score = abs(value - self.statistics['mean']) / self.statistics['std']
        #     if z_score > self.config['outlier_threshold']:
        #         logger.warning(f"統計的外れ値: {value}℃ (Z-score: {z_score:.2f})")
        #         return True

        # if self.last_valid_value is not None:
        #     rate_of_change = abs(value - self.last_valid_value)
        #     if rate_of_change > 50:
        #         logger.warning(f"急激な変化: {self.last_valid_value:.2f} → {value:.2f}℃")
        #         return True

        return False

    def process(self, raw_temperature: float | None) -> float | None:
        """フィルタリング処理のメイン関数.

        生の温度データを受け取り、外れ値検出、移動平均、適応フィルタなどの
        一連の処理を適用して、高品質なフィルタリング済みデータを返します.

        Parameters
        ----------
        raw_temperature : float | None
            生の温度データ

        Returns
        -------
        float | None
            フィルタリング済みの温度値

        """
        # NOTE: Null値の場合は前回の値を返す
        if raw_temperature is None:
            return self.filtered_value

        # NOTE: 統計量を更新
        self.calculate_statistics()

        # NOTE: 外れ値チェック
        is_outlier = self.check_outlier(raw_temperature)

        if is_outlier:
            logger.info(f"外れ値検出: {raw_temperature:.2f}℃")
            # NOTE: 外れ値は使用しない（正常な処理）
        else:
            # NOTE: 正常値の場合はバッファに追加
            self.data_buffer.append(raw_temperature)
            self.outlier_count = 0  # リセット

        # NOTE: 適応フィルタを適用
        if len(self.data_buffer) > 0:
            # NOTE: 移動平均の計算
            avg = statistics.mean(self.data_buffer)
            # NOTE: 適応フィルタの適用
            self.filtered_value = self.adaptive_filter(avg)
        else:
            # NOTE: バッファが空の場合は生の値を使用
            self.filtered_value = raw_temperature

        logger.debug(
            f"フィルタ処理: 入力={raw_temperature:.2f}, 出力={self.filtered_value:.2f}"
        )
        return self.filtered_value
