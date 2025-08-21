"""システム設定管理モジュール.

このモジュールでは、温度センサーシステムの各コンポーネントの設定値を定義します.
センサー設定、フィルター設定、キャリブレーション設定、出力設定、および
システム全体の設定が含まれています.
"""

# センサー設定
SENSOR_CONFIG = {
    "port": "/dev/ttyUSB0",  # シリアルポート
    "baudrate": 9600,  # ボーレート
    "timeout": 1.0,  # タイムアウト（秒）
    "retry_count": 3,  # 読み取り失敗時の再試行回数
    "sensor_type": "PT100",  # PT100温度センサー
    "adc_resolution": 12,  # 12ビットADC（アナログデジタルコンバーター）
    "reference_voltage": 3.3,  # 基準電圧（V）
}

# フィルター設定
FILTER_CONFIG = {
    "moving_average_window": 5,  # 移動平均のウィンドウサイズ
    "outlier_threshold": 3.0,  # 外れ値判定のための標準偏差の倍数
    "min_valid_temp": -40,  # 有効な最小温度（℃）
    "max_valid_temp": 125,  # 有効な最大温度（℃）
    "adaptive_filter": True,  # 適応フィルタを有効化
    "noise_level": 0.5,  # ノイズレベル推定値
}


def load_calibration_config() -> dict:
    """キャリブレーション設定を読み込む.

    本来はJSONファイルからキャリブレーション設定を読み込みますが、
    この実装では直接設定値を返します.

    Returns
    -------
    dict
        キャリブレーション設定を含む辞書. 以下のキーが含まれます:
        - method: キャリブレーション手法（多項式補正など）
        - coefficients: 多項式の係数 [a0, a1, a2, a3]
        - reference_points: キャリブレーションの基準点
        - temperature_unit: 温度単位
        - last_calibration: 最終キャリブレーション日
        - calibration_interval_days: キャリブレーション間隔（日）

    Notes
    -----
    実際のシステムでは、この関数はJSONファイルまたはデータベースから
    設定を読み込むように実装されるべきです.

    """
    # NOTE: 実際にはJSONファイルから読み込むが、ここでは直接定義
    return {
        "method": "polynomial",  # 多項式補正
        "coefficients": [
            0.0,
            1.0,
            0.0,
            0.0,
        ],  # a0, a1, a2, a3 (温度をそのまま通す: T = T)
        "reference_points": [
            {"raw": 0, "actual": -40},
            {"raw": 1000, "actual": 0},
            {"raw": 2048, "actual": 25},
            {"raw": 3000, "actual": 85},
            {"raw": 4095, "actual": 125},
        ],
        "temperature_unit": "celsius",  # celsius, fahrenheit, kelvin
        "last_calibration": "2024-01-15",
        "calibration_interval_days": 90,
    }


# NOTE: キャリブレーション設定を読み込む
CALIBRATION_CONFIG = load_calibration_config()

# 出力設定
OUTPUT_CONFIG = {
    "format": "json",  # 出力フォーマット（json, text）
    "decimal_places": 2,  # 小数点以下の桁数
    "unit": "celsius",  # 温度単位（celsius, fahrenheit, kelvin）
    "alarm_thresholds": {
        "low": 10,  # 低温アラームしきい値（℃）
        "high": 60,  # 高温アラームしきい値（℃）
    },
    "rate_of_change_limit": 5.0,  # 1秒あたりの最大変化量（℃/s）
}

# システム設定
SYSTEM_CONFIG = {
    "sampling_rate": 10,  # サンプリングレート（Hz）
    "buffer_size": 100,  # バッファサイズ
    "state_machine_timeout": 30,  # 状態マシンのタイムアウト（秒）
    "error_recovery_attempts": 3,  # エラー回復試行回数
    "operation_mode": "normal",  # 動作モード（normal, calibration, test）
}
