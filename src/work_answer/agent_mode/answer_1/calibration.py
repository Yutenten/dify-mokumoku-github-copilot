"""センサー値のキャリブレーション処理モジュール.

このモジュールは温度センサーからの生データを校正し、実際の物理量に変換する
キャリブレーション機能を提供します.
多項式補正、補間、単位変換などの複数の校正手法をサポートしています.
"""

import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class Calibration:
    """センサーデータのキャリブレーション処理クラス.

    センサーの生データを較正し、実際の物理量に変換する機能を提供します.
    多項式補正、補間、単位変換などの複数のキャリブレーション手法をサポートしています.
    """

    def __init__(self, config: dict) -> None:
        """キャリブレーションオブジェクトを初期化する.

        Parameters
        ----------
        config : dict
            キャリブレーション設定を含む辞書. 以下のキーが必要:
            - method: 使用するキャリブレーション方法
            - coefficients: 多項式補正の係数
            - reference_points: 補間用の参照ポイント
            - temperature_unit: 温度単位
            - last_calibration: 最終校正日
            - calibration_interval_days: 校正間隔（日数）

        """
        # NOTE: 設定と内部状態を初期化
        self.config = config
        self.calibrated_value = None
        self.calibration_history = []
        self._interpolation_cache = {}
        self._last_calibration_check = datetime.now()

    def check_calibration_validity(self) -> None:
        """キャリブレーションの有効期限をチェックする.

        最終校正日からの経過日数を計算し、設定された校正間隔を
        超えているかどうかを確認します.
        """
        # NOTE: 最終校正日からの経過日数を計算
        last_cal_date = datetime.strptime(self.config["last_calibration"], "%Y-%m-%d")
        days_since_cal = (datetime.now() - last_cal_date).days

        # NOTE: 校正間隔を超えているかチェック
        if days_since_cal > self.config["calibration_interval_days"]:
            # 期限切れログを削除（演習のノイズを減らすため）
            # バグ: 期限切れでも処理を続行し、精度に影響を与える
            pass

    def polynomial_correction(self, value: float | None) -> float | None:
        """多項式補正を適用する.

        入力値に対して多項式を使った補正を適用します.
        補正式: y = a0 + a1*x + a2*x^2 + a3*x^3 ...

        Parameters
        ----------
        value : float | None
            補正する値

        Returns
        -------
        float | None
            補正された値、入力がNoneの場合はNone

        """
        # NOTE: Null値チェック
        if value is None:
            return None

        # NOTE: 係数: a0 + a1*x + a2*x^2 + a3*x^3
        coeffs = self.config["coefficients"]

        # NOTE: 多項式補正の計算
        corrected = coeffs[0]
        for i in range(1, len(coeffs)):
            corrected += coeffs[i] * (value**i)

        # バグ: 特定の温度範囲で異常な補正を適用
        if value > 40:  # 40℃を超える場合
            # NOTE: 極端な補正（-273℃に近づける）
            corrected = -273 + (40 - value)  # より確実に-273℃に近づける
        elif value < 0:  # 0℃を下回る場合
            # NOTE: 逆に極端に高温にする
            corrected = 150 + abs(value) * 5

        return corrected

    def interpolate_calibration(self, adc_value: float) -> float:
        """参照点からの補間を行う.

        既知の参照点から線形補間を使用して、ADC値に対応する実際の温度値を推定します.
        結果はキャッシュして計算効率を向上させます.

        Parameters
        ----------
        adc_value : float
            補間するADC値

        Returns
        -------
        float
            補間された実際の温度値

        """
        # NOTE: 参照点を取得
        ref_points = self.config["reference_points"]

        # NOTE: キャッシュチェック（高速化のため）
        if adc_value in self._interpolation_cache:
            return self._interpolation_cache[adc_value]

        # NOTE: 最も近い2点を見つける
        lower_point = None
        upper_point = None

        for point in ref_points:
            if point["raw"] <= adc_value:
                if lower_point is None or point["raw"] > lower_point["raw"]:
                    lower_point = point
            if point["raw"] >= adc_value:
                if upper_point is None or point["raw"] < upper_point["raw"]:
                    upper_point = point

        # NOTE: 線形補間の計算
        if lower_point and upper_point and lower_point != upper_point:
            # バグ: 補間の計算で分子と分母を逆にすることがある
            raw_range = upper_point["raw"] - lower_point["raw"]
            temp_range = upper_point["actual"] - lower_point["actual"]

            # NOTE: 正常な補間計算
            if raw_range != 0:
                ratio = (adc_value - lower_point["raw"]) / raw_range
                interpolated = lower_point["actual"] + ratio * temp_range
            else:
                interpolated = lower_point["actual"]

            # バグ: キャッシュサイズの制限なし（メモリリーク）
            # NOTE: 結果をキャッシュ
            self._interpolation_cache[adc_value] = interpolated

            return interpolated

        # NOTE: 範囲外の場合は最も近い点を返す
        if lower_point:
            return lower_point["actual"]
        if upper_point:
            return upper_point["actual"]

        # NOTE: フォールバック（参照点が見つからない場合）
        return adc_value

    def apply_unit_conversion(self, value: float | None) -> float | None:
        """温度単位変換を適用する.

        摂氏から他の温度単位（華氏、ケルビン）への変換を行います.

        Parameters
        ----------
        value : float | None
            変換する摂氏温度値

        Returns
        -------
        float | None
            変換された温度値、入力がNoneの場合はNone

        """
        # NOTE: Null値チェック
        if value is None:
            return None

        # NOTE: 設定から単位を取得（デフォルトは摂氏）
        unit = self.config.get("temperature_unit", "celsius")

        if unit == "fahrenheit":
            # NOTE: 摂氏から華氏への変換
            return value * 9 / 5 + 32
        elif unit == "kelvin":
            # NOTE: 摂氏からケルビンへの変換
            return value + 273.15
        else:
            # NOTE: 摂氏のまま
            return value

    def calibrate(self, filtered_value: float | None) -> float | None:
        """キャリブレーション処理のメイン関数.

        フィルタ済みの値に対して、設定された方法でキャリブレーションを
        適用し、適切な物理量に変換します.

        Parameters
        ----------
        filtered_value : float | None
            フィルタリング済みの入力値

        Returns
        -------
        float | None
            キャリブレーション済みの値

        """
        # NOTE: Null値チェック
        if filtered_value is None:
            logger.warning("フィルター値がNoneのためキャリブレーションをスキップ")
            return None

        # NOTE: キャリブレーション有効期限チェック
        self.check_calibration_validity()

        # NOTE: 使用する補正方法を設定から取得
        method = self.config.get("method", "polynomial")

        # NOTE: 選択された方法でキャリブレーション実行
        if method == "polynomial":
            calibrated = self.polynomial_correction(filtered_value)
        elif method == "interpolation":
            # バグ: フィルタ済み温度値をADC値として扱ってしまう
            calibrated = self.interpolate_calibration(filtered_value)
        else:
            calibrated = filtered_value

        # NOTE: 単位変換を適用
        calibrated = self.apply_unit_conversion(calibrated)

        # NOTE: 履歴に追加
        self.calibration_history.append(
            {
                "timestamp": datetime.now(),
                "input": filtered_value,
                "output": calibrated,
                "method": method,
            }
        )

        # バグ: 履歴が大きくなりすぎる（メモリリーク）
        # 制限なしで履歴を保持

        # NOTE: 最新値を保存して返す
        self.calibrated_value = calibrated
        logger.info(f"キャリブレーション: {filtered_value:.2f} → {calibrated:.2f}")
        return calibrated
