"""メイン処理モジュール.

このモジュールはセンサーシステム全体の実行フローを制御します.
温度センサーからデータを読み取り、フィルタリング、キャリブレーション、出力の
各プロセスを管理します.また、異常値の検出と記録も行います.
"""

import logging
import time
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from sensor_driver import TemperatureSensor

# ログ設定
logging.basicConfig(
    level=logging.INFO,  # DEBUGからINFOに変更（ログが多すぎるため）
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)


def simulate_environmental_change(sensor: "TemperatureSensor", iteration: int) -> None:
    """環境変化をシミュレートしてセンサーの動作を変更する.

    特定のイテレーション（4の倍数）でセンサーの内部状態を変更し、
    特殊な状態や異常値を生成するように設定します.

    Parameters
    ----------
    sensor : TemperatureSensor
        操作するセンサーオブジェクト
    iteration : int
        現在のイテレーション番号

    Notes
    -----
    4の倍数のイテレーションで、センサーの内部状態を変更してエンディアン問題を
    シミュレートします.これにより意図的に異常値が発生します.

    """
    # NOTE: 4回ごとに特殊な状態を作りだし、意図的に異常値を生成
    if iteration > 0 and iteration % 4 == 0:
        # センサーの内部状態を変更（エンディアン問題を誘発）
        sensor._use_alternate_formula = True
        logging.info(f"*** 特殊状態発生: イテレーション {iteration} ***")
    else:
        sensor._use_alternate_formula = False


def run_sensor_system() -> None:
    """センサーシステムのメイン処理を実行する.

    システムの各コンポーネント（センサー、フィルター、キャリブレーション、出力）を
    初期化し、データ読み取りから出力までの一連のプロセスを繰り返し実行します.
    また、異常値の検出と分析も行います.

    Notes
    -----
    このメソッドは12サイクルの処理を実行し、各サイクルでセンサーデータの読み取り、
    フィルタリング、キャリブレーション、出力の処理を行います.
    また、異常値（10℃未満または40℃超）の検出と記録も行い、最終的に分析結果を出力します.

    """
    # NOTE: 各モジュールをコンフィグに基づいて初期化
    sensor = TemperatureSensor(SENSOR_CONFIG)
    filter = DataFilter(FILTER_CONFIG)
    calibration = Calibration(CALIBRATION_CONFIG)
    output = OutputController(OUTPUT_CONFIG)

    # NOTE: 異常値検出用の変数をtryブロック外で定義し、finallyで必ず結果を出力できるようにする
    anomaly_detected = False
    anomaly_values = []

    try:
        # センサーに接続
        sensor.connect()

        # NOTE: センサーがウォームアップ状態を抜けるまで待機
        while sensor.state == SensorState.WARMING_UP:
            time.sleep(0.5)
            sensor._check_warmup_complete()

        # メインループ
        logging.info("\n===== センサーシステム開始 =====")
        for i in range(12):  # 12回のサンプリング（4の倍数パターンが見やすい）
            logging.info(f"\n--- 測定サイクル {i + 1} ---")

            # NOTE: 一部のサイクルで意図的に異常値を発生させる環境変化をシミュレート
            simulate_environmental_change(sensor, i)

            # NOTE: 1. センサーから生データを読み取り
            raw_value = sensor.read_raw_value()
            if raw_value is None:
                continue

            # NOTE: 2. 生データから温度値に変換
            temperature = sensor.convert_to_temperature(raw_value)
            logging.info(f"センサー温度: {temperature:.2f}℃")

            # NOTE: 3. 移動平均とスパイク除去によるフィルタリング
            filtered = filter.process(temperature)
            if filtered is not None:
                logging.info(f"フィルター後: {filtered:.2f}℃")

            # NOTE: 4. キャリブレーション関数で値を補正
            calibrated = calibration.calibrate(filtered)
            if calibrated is not None:
                logging.info(f"キャリブレーション後: {calibrated:.2f}℃")

            # NOTE: 5. 最終出力（アラームチェック、値検証、フォーマット）
            output_result = output.output(calibrated)
            # 出力結果の利用 (F841エラー回避)
            _ = output_result

            # NOTE: 外れ値検出（センサー温度が正常範囲外かをチェック）
            if temperature is not None:
                logging.info(
                    f"DEBUG: サイクル{i + 1} - センサー温度チェック: {temperature:.2f}℃"
                )

                # 外れ値検出（センサー温度が正常範囲外）
                is_outlier = temperature > 40 or temperature < 10

                logging.info(f"DEBUG: 外れ値判定結果: {is_outlier}")

                if is_outlier:
                    if not anomaly_detected:
                        logging.error("\n!!! 外れ値パターン検出 !!!")
                        anomaly_detected = True

                    # NOTE: 外れ値情報を詳細に記録して後で分析できるようにする
                    logging.warning(
                        f"外れ値検出: サイクル{i + 1} - センサー温度 {temperature:.2f}℃"
                    )
                    anomaly_values.append(
                        {
                            "cycle": i + 1,
                            "raw": raw_value,
                            "temperature": temperature,
                            "filtered": filtered,
                            "calibrated": calibrated,
                        }
                    )
                    logging.info(
                        f"DEBUG: anomaly_values現在の件数: {len(anomaly_values)}"
                    )
            else:
                logging.warning(f"DEBUG: サイクル{i + 1} - temperature値がNone")

            # NOTE: サンプリングレートを維持するための待機
            time.sleep(1.0 / SYSTEM_CONFIG["sampling_rate"])

    except Exception as e:
        logging.error(f"システムエラー: {e}", exc_info=True)

    finally:
        # NOTE: 異常値の分析（例外が発生しても必ず実行して結果を出力）
        logging.error("\n===== 最終システム分析 =====")
        logging.error("処理サイクル数: 12")

        # NOTE: 変数の存在確認とデバッグ情報を出力
        try:
            logging.error(f"DEBUG: anomaly_detected = {anomaly_detected}")
            logging.error(f"DEBUG: anomaly_values = {anomaly_values}")
            detected_status = "あり" if anomaly_detected else "なし"
            anomaly_count = len(anomaly_values)
        except NameError as e:
            logging.error(f"DEBUG: NameError occurred: {e}")
            detected_status = "エラー(変数未定義)"
            anomaly_count = "エラー"

        logging.error(f"外れ値検出: {detected_status}")
        logging.error(f"収集した外れ値: {anomaly_count}件")

        # NOTE: 収集した外れ値の詳細情報を出力
        if anomaly_count != "エラー" and anomaly_count > 0:
            logging.error("\n===== 収集した外れ値の詳細 =====")
            for i, anomaly in enumerate(anomaly_values, 1):
                logging.error(f"外れ値 {i}:")
                logging.error(f"  サイクル: {anomaly['cycle']}")
                logging.error(f"  生データ: {anomaly['raw']}")
                logging.error(f"  センサー温度: {anomaly['temperature']:.2f}℃ ← 外れ値")
                logging.error(f"  フィルター後: {anomaly['filtered']:.2f}℃")
                logging.error(f"  最終値: {anomaly['calibrated']:.2f}℃")
                logging.error("")
        else:
            logging.error(
                "✅ 外れ値は検出されませんでした（これ自体が問題の可能性があります）"
            )


if __name__ == "__main__":
    # NOTE: 必要なモジュールをインポート
    from calibration import Calibration
    from config import (
        CALIBRATION_CONFIG,
        FILTER_CONFIG,
        OUTPUT_CONFIG,
        SENSOR_CONFIG,
        SYSTEM_CONFIG,
    )
    from data_filter import DataFilter
    from output_controller import OutputController
    from sensor_driver import SensorState, TemperatureSensor

    # システムを実行
    run_sensor_system()
