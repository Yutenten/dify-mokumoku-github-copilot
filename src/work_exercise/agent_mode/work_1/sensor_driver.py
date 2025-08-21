"""センサードライバーモジュール.

ハードウェアからデータを読み取り、温度値に変換する機能を提供します.
センサーの状態管理やエラーハンドリングも含まれています.
"""

import logging
import math
import random
import time
from enum import Enum

logger = logging.getLogger(__name__)


class SensorState(Enum):
    """センサー状態を表す列挙型.

    センサーのライフサイクルにおける各状態を定義します.
    状態遷移に基づいて適切な動作を制御します.
    """

    IDLE = 0  # 待機中
    WARMING_UP = 1  # ウォームアップ中
    READY = 2  # 準備完了
    READING = 3  # 読み取り中
    ERROR = 4  # エラー状態
    CALIBRATING = 5  # 校正中


class TemperatureSensor:
    """温度センサードライバークラス.

    センサーハードウェアとの通信を管理し、生データの読み取りと
    温度値への変換を行います.状態管理機能を備えています.
    """

    def __init__(self, config: dict) -> None:
        """温度センサーを初期化する.

        Parameters
        ----------
        config : dict
            センサー設定を含む辞書. 以下のキーが必要:
            - port: 通信ポート
            - baudrate: 通信速度
            - timeout: タイムアウト時間
            - retry_count: 再試行回数
            - sensor_type: センサータイプ
            - adc_resolution: ADC解像度
            - reference_voltage: 基準電圧

        """
        # NOTE: センサー設定と状態を初期化
        self.config = config
        self.state = SensorState.IDLE
        self.is_connected = False
        self._raw_value = 0
        self._error_count = 0
        self._read_count = 0
        self._last_read_time = 0
        self._warmup_start_time: float | None = None
        self._adc_buffer = []
        self._use_alternate_formula = False  # 代替計算式の使用フラグ

    def connect(self) -> None:
        """センサーに接続する."""
        logger.info(f"センサーに接続中... ポート: {self.config['port']}")
        time.sleep(0.1)
        self.is_connected = True
        self.state = SensorState.WARMING_UP
        self._warmup_start_time = time.time()
        logger.info("センサー接続完了、ウォームアップ開始")

    def _check_warmup_complete(self) -> bool:
        """ウォームアップが完了したかチェックする."""
        if self.state == SensorState.WARMING_UP:
            if self._warmup_start_time is not None:
                elapsed = time.time() - self._warmup_start_time
                if elapsed > 2.0:  # 2秒のウォームアップ
                    self.state = SensorState.READY
                    logger.info("ウォームアップ完了")
                    return True
            else:
                logger.warning("ウォームアップ開始時刻が未設定です")
        return self.state == SensorState.READY

    def _simulate_adc_reading(self) -> int:
        """ADC読み取りをシミュレートする."""
        base_value = 2048  # 25℃相当

        # 温度ドリフトをシミュレート（小さくする）
        drift = 20 * math.sin(time.time() / 30)  # 30秒周期のドリフト

        # ランダムノイズ（小さくする）
        noise = random.gauss(0, 5)

        # まれに発生するスパイクノイズ（最初の3回は発生しない）
        if self._read_count > 3 and random.random() < 0.005:  # 0.5%の確率
            spike = random.choice([-100, 100])
            noise += spike

        # バグ: 特定の条件下でADC値がビット反転する
        adc_value = int(base_value + drift + noise)

        # バグの核心: 読み取り回数が4の倍数の時、ADC値に異常が発生
        # これは実際のハードウェアでエンディアンの問題として発生することがある
        if self._read_count % 4 == 0 and self._read_count > 0:
            # 4の倍数回目は段階的に異常値を作る
            if self._read_count == 4:
                # 軽微な異常（1000程度加算）
                adc_value += 1000
            elif self._read_count == 8:
                # より大きな異常（2000程度減算）
                adc_value -= 2000
            elif self._read_count == 12:
                # 極端な異常（大幅に加算して確実に40℃超過）
                adc_value += 4000  # 確実に125℃程度にする
            else:
                # その他の4の倍数では中程度の異常
                adc_value += random.choice([-1500, 1500])
            logger.debug(f"読み取り回数 {self._read_count}: エンディアンバグ発生")

        return max(0, min(4095, adc_value))  # 12ビット範囲にクリップ

    def read_raw_value(self) -> int | None:
        """生のセンサー値を読み取る."""
        if not self.is_connected:
            raise ConnectionError("センサーが接続されていません")

        if not self._check_warmup_complete():
            logger.warning("センサーウォームアップ中...")
            return None

        self.state = SensorState.READING
        self._read_count += 1

        # タイミングチェック
        current_time = time.time()
        if self._last_read_time > 0:
            interval = current_time - self._last_read_time
            if interval < 0.05:  # 50ms未満の読み取り間隔
                logger.warning(f"読み取り間隔が短すぎます: {interval:.3f}秒")

        self._last_read_time = current_time

        # ADC値を取得
        adc_value = self._simulate_adc_reading()
        self._adc_buffer.append(adc_value)

        # バッファサイズ制限
        if len(self._adc_buffer) > 20:
            self._adc_buffer.pop(0)

        self._raw_value = adc_value
        self.state = SensorState.READY

        logger.debug(f"ADC値: {self._raw_value} (読み取り回数: {self._read_count})")
        return self._raw_value

    def convert_to_temperature(self, raw_value: int | None) -> float | None:
        """ADC値を温度に変換（線形近似）する."""
        if raw_value is None:
            return None

        # 基本的な線形変換（ADC値 2048 = 25℃を基準）
        base_adc = 2048  # 25℃相当のADC値
        base_temp = 25  # 基準温度
        temp_per_adc = 0.025  # ADC値1あたり0.025℃の変化

        # 基本計算（正常時）
        temperature = base_temp + (raw_value - base_adc) * temp_per_adc

        # しかし、特定の条件下で別の計算式を使用（バグ）
        if hasattr(self, "_use_alternate_formula") and self._use_alternate_formula:
            # バグ: 代替式では係数を間違える
            temperature = (
                base_temp + (raw_value - base_adc) * temp_per_adc * 3
            )  # 3倍の感度

        logger.debug(f"温度変換: ADC={raw_value} → 温度={temperature:.2f}℃")
        return temperature
