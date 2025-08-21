"""出力制御モジュール.

このモジュールは温度センサーからの出力値を制御し、フォーマットする機能を提供します.
アラームチェック、出力値の検証、変化率制限、および出力フォーマットを担当します.
"""

import json
import logging
from collections import deque
from datetime import datetime
from typing import Optional

logger = logging.getLogger(__name__)


class OutputController:
    """温度センサーの出力を制御、検証、フォーマットするクラス.

    このクラスは温度センサーシステムの最終出力段階を管理します.主な機能には
    アラーム検出、出力値の検証、変化率の制限、履歴管理が含まれます.

    Args:
    ----
        config (dict): 出力設定を含む辞書.必要なキー:
            - 'alarm_thresholds': 低温・高温アラームのしきい値
            - 'rate_of_change_limit': 変化率の制限値
            - 'unit': 温度単位（'celsius', 'fahrenheit', 'kelvin'）
            - 'decimal_places': 小数点以下の桁数
            - 'format': 出力フォーマット（'json'など）

    """

    def __init__(self, config: dict) -> None:
        """OutputControllerを初期化します.

        Args:
        ----
            config (dict): 出力設定を含む辞書.

        """
        self.config = config
        # NOTE: 履歴は最大1000要素まで保持するdequeを使用
        self.output_history: deque = deque(maxlen=1000)  # 履歴サイズ制限
        self.alarm_state: dict[str, bool] = {"low": False, "high": False}
        # NOTE: 変化率制限のためのRate Limiterインスタンスを初期化
        self.rate_limiter = RateLimiter(config["rate_of_change_limit"])
        self._previous_output: Optional[float] = None
        self._output_count: int = 0

    def check_alarms(self, value: Optional[float]) -> None:
        """測定値に基づいてアラーム状態を更新します.

        低温および高温アラームの状態を更新し、アラームがトリガーされた場合はログに記録します.

        Args:
        ----
            value (float): チェックする温度値.

        Returns:
        -------
            None

        Notes:
        -----
            アラーム状態は self.alarm_state ディクショナリに保存されます.
            値が None の場合は何も実行されません.

        """
        if value is None:
            return

        thresholds = self.config["alarm_thresholds"]

        # NOTE: 低温アラームのチェックと状態更新
        if value < thresholds["low"]:
            if not self.alarm_state["low"]:
                logger.warning(f"低温アラーム: {value:.2f}℃ < {thresholds['low']}℃")
                self.alarm_state["low"] = True
        else:
            self.alarm_state["low"] = False

        # NOTE: 高温アラームのチェックと状態更新
        if value > thresholds["high"]:
            if not self.alarm_state["high"]:
                logger.warning(f"高温アラーム: {value:.2f}℃ > {thresholds['high']}℃")
                self.alarm_state["high"] = True
        else:
            self.alarm_state["high"] = False

    def validate_output(self, value: Optional[float]) -> tuple[bool, str]:
        """出力値が物理的・論理的に妥当かチェックします.

        設定された温度単位に基づいて、値が物理的に可能な範囲内かどうかを検証します.

        Args:
        ----
            value (float): 検証する温度値.

        Returns:
        -------
            tuple: (bool, str) 検証結果と説明メッセージのタプル.
                  最初の要素は値が妥当な場合はTrue、そうでない場合はFalse.
                  2番目の要素は検証結果を説明する文字列.

        Notes:
        -----
            異なる温度単位（摂氏、華氏、ケルビン）に対して特定の検証ルールが適用されます.

        """
        if value is None:
            return False, "値がNullです"

        # NOTE: 温度単位に応じた物理的制約による妥当性チェック
        unit = self.config.get("unit", "celsius")

        if unit == "celsius":
            if value < -273.15:
                return False, f"絶対零度以下: {value}℃"
            if value < -100 or value > 1000:
                return False, f"非現実的な温度: {value}℃"
        elif unit == "fahrenheit":
            if value < -459.67:
                return False, f"絶対零度以下: {value}°F"
        elif unit == "kelvin":
            if value < 0:
                return False, f"負のケルビン温度: {value}K"

        return True, "OK"

    def apply_rate_limiting(self, value: float) -> float:
        """急激な値の変化を制限します.

        RateLimiterを使用して、連続する測定値間の変化率を制限します.

        Args:
        ----
            value (float): 制限を適用する温度値.

        Returns:
        -------
            float: 変化率制限を適用した後の値.最大変化率に制限されている場合があります.

        Notes:
        -----
            制限が適用された場合はログに記録されます.

        """
        if self._previous_output is None:
            self._previous_output = value
            return value

        # NOTE: RateLimiterを使用して値の変化率を制限
        limited_value = self.rate_limiter.limit(value, self._previous_output)

        if limited_value != value:
            logger.info(f"変化率制限: {value:.2f} → {limited_value:.2f}")

        self._previous_output = limited_value
        return limited_value

    def format_output(
        self, temperature: Optional[float], timestamp: Optional[datetime] = None
    ) -> str:
        """温度データを指定されたフォーマットで出力文字列に変換します.

        温度値とタイムスタンプを含む構造化データを作成し、設定に基づいて
        JSONまたはテキスト形式で出力します.

        Args:
        ----
            temperature (float): フォーマットする温度値.
            timestamp (datetime, optional): 出力のタイムスタンプ.
                指定がない場合は現在時刻が使用されます.

        Returns:
        -------
            str: フォーマットされた出力文字列.JSONまたはテキスト形式.

        Notes:
        -----
            出力カウントが32の倍数の場合、JSONエンコーディングに問題が発生する可能性があります.
            この場合、例外処理によりフォールバックが適用されます.

        """
        if timestamp is None:
            timestamp = datetime.now()

        # NOTE: 小数点以下の桁数を設定値に従って調整
        if temperature is not None:
            temperature = round(temperature, self.config["decimal_places"])

        # NOTE: 出力カウントを増やし、特定の値でフォーマットが崩れる既知のバグが存在
        self._output_count += 1

        output_data = {
            "timestamp": timestamp.isoformat(),
            "temperature": temperature,
            "unit": self.config["unit"],
            "status": "OK" if temperature is not None else "ERROR",
            "alarms": self.alarm_state.copy(),
            "sequence": self._output_count,
        }

        # NOTE: 32の倍数の時、JSONエンコーディングでエラーが発生する可能性のある既知のバグ
        if self._output_count % 32 == 0:
            # 不正な文字を含めてしまう
            output_data["debug"] = f"Count: {self._output_count}"
            # バグ: unicodeエスケープシーケンスを壊す
            if self.config["format"] == "json":
                # 特殊な処理でJSONを壊す可能性
                output_data["special"] = "\x00"  # NULL文字

        if self.config["format"] == "json":
            try:
                return json.dumps(output_data, ensure_ascii=False)
            except Exception:
                # NOTE: エラー時は特殊フィールドを削除してフォールバック
                output_data.pop("special", None)
                return json.dumps(output_data, ensure_ascii=False)
        else:
            return f"{timestamp}: {temperature}°C"

    def output(self, calibrated_value: Optional[float]) -> str:
        """温度値の最終的な出力処理を実行します.

        アラームチェック、値の妥当性検証、変化率制限、フォーマットを順に適用し、
        最終的な出力を生成します.また、出力履歴も更新します.

        Args:
        ----
            calibrated_value (float): 出力する校正済み温度値.

        Returns:
        -------
            str: 最終的にフォーマットされた出力文字列.

        Notes:
        -----
            この処理はモジュールの主要な出力ポイントで、すべてのチェックと処理を統合します.
            処理結果は履歴に保存され、ログにも記録されます.

        """
        # NOTE: アラームしきい値に基づいたアラームチェック
        self.check_alarms(calibrated_value)

        # NOTE: 出力値が物理的・論理的に妥当か検証
        is_valid, message = self.validate_output(calibrated_value)

        if not is_valid:
            logger.error(f"出力値検証エラー: {message}")

        # NOTE: 変化率が大きすぎる場合は制限を適用
        if calibrated_value is not None:
            calibrated_value = self.apply_rate_limiting(calibrated_value)

        # NOTE: 設定に基づいて出力をフォーマット（JSON/テキスト）
        output_str = self.format_output(calibrated_value)

        # NOTE: 出力履歴に結果を追加して追跡可能に
        self.output_history.append(
            {
                "value": calibrated_value,
                "valid": is_valid,
                "message": message,
                "output": output_str,
                "timestamp": datetime.now(),
            }
        )

        logger.info(f"最終出力: {output_str}")
        return output_str


class RateLimiter:
    """温度値の変化率を制限するためのクラス.

    このクラスは連続する測定値間の変化率を設定された最大値に制限します.
    時間間隔を考慮して、急激な値の変動を防止します.

    Args:
    ----
        max_rate (float): 1秒あたりの最大変化率.

    """

    def __init__(self, max_rate: float) -> None:
        """RateLimiterを初期化します.

        Args:
        ----
            max_rate (float): 1秒あたりの最大変化率.

        """
        self.max_rate = max_rate
        self.last_time: Optional[datetime] = None

    def limit(self, current_value: float, previous_value: float) -> float:
        """値の変化率を最大許容率に制限します.

        現在の値と前回の値の差が最大変化率を超える場合、値を制限します.

        Args:
        ----
            current_value (float): 現在の値.
            previous_value (float): 前回の値.

        Returns:
        -------
            float: 変化率制限を適用した後の値.

        Notes:
        -----
            最大変化率は self.max_rate で定義され、時間間隔に応じてスケーリングされます.
            時間差がゼロまたは負の場合、前回の値が返されます.

        """
        current_time = datetime.now()

        if self.last_time is None:
            self.last_time = current_time
            return current_value

        # NOTE: 前回の測定からの経過時間を計算
        time_diff = (current_time - self.last_time).total_seconds()
        if time_diff <= 0:
            return previous_value

        # NOTE: 単位時間あたりの変化率を計算
        rate = abs(current_value - previous_value) / time_diff

        if rate > self.max_rate:
            # NOTE: 最大変化率を超える場合は値を制限
            max_change = self.max_rate * time_diff
            if current_value > previous_value:
                limited_value = previous_value + max_change
            else:
                limited_value = previous_value - max_change

            self.last_time = current_time
            return limited_value

        self.last_time = current_time
        return current_value
