# ======================================================================
# GitHub Copilot演習1: /explainコマンドでコード理解を深めよう！
# ======================================================================


import time
from enum import Enum


class DeviceState(Enum):
    """デバイスの状態を表す列挙型クラス.

    各状態はデバイスのライフサイクルにおけるフェーズを示します。
    """

    OFF = "電源OFF"
    STANDBY = "待機中"
    INITIALIZING = "初期化中"
    READY = "準備完了"
    RUNNING = "動作中"
    ERROR = "エラー状態"
    MAINTENANCE = "メンテナンス中"


class DeviceStateMachine:  # noqa: D101
    def __init__(self, device_name: str = "Unknown Device") -> None:  # noqa: D107
        self.device_name = device_name
        self.current_state = DeviceState.OFF
        self.previous_state = None
        self.error_message = None
        self.initialization_progress = 0

        self.state_history = []
        self.state_change_time = time.time()
