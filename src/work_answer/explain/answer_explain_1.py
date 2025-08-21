# ======================================================================
# GitHub Copilot演習2: /explainコマンドでコード理解を深めよう！（状態機械パターン）
# ======================================================================
"""GitHub Copilotの/explainコマンドを使ってコードの理解を深める演習です.

この演習の目標:
1. /explainコマンドの基本的な使い方をマスター
2. 複雑なアルゴリズムの動作原理を理解する力を身につける
3. 組み込み開発でよく使われるパターンをコードレビューや設計に活用できるスキルを習得

/explainコマンドの使い方:
1. 理解したいコードを選択（マウスドラッグまたはCtrl+A）
2. GitHub Copilot Chatを開く（Ctrl+Shift+I）
3. チャット欄に「/explain」と入力してEnter
4. 日本語での詳しい解説を確認

実行方法（コマンドライン）:
# デバイス状態機械のテスト実行
python -c "from explain_device_state_machine import test_device_state_machine; test_device_state_machine()"

# 単純な起動シーケンスのサンプル
python -c "
from explain_device_state_machine import DeviceStateMachine
device = DeviceStateMachine('センサーモジュール')
device.power_on()
device.initialize()
device.start_operation()
print(f'現在の状態: {device.get_current_state()}')
"
"""

import time
from enum import Enum
from typing import List

# =============================================================================
# 例題2: 状態機械パターン - デバイス制御システム
# =============================================================================
"""
【/explainコマンド演習 - 例題2】
組み込みシステムのデバイス制御でよく使われる状態機械パターンの実装です.
センサー、モーター、通信モジュールなどの制御に応用されます.

【学習の流れ】
1. DeviceState列挙型とDeviceStateMachineクラスを選択
2. 「/explain」で状態遷移の仕組みを理解
3. 組み込み制御での応用について質問

【Copilotチャットで詳しく質問】
「この状態機械パターンの利点と適用場面は？」
「状態遷移テーブルの設計原則は？」
「エラー処理と回復機能の実装方法は？」
「実際の組み込み機器での具体的な応用例は？」
"""


class DeviceState(Enum):
    """デバイスの動作状態を定義する列挙型.

    組み込みシステムで一般的に使用される典型的な状態遷移を表現します.
    各状態は、デバイスのライフサイクルにおける特定の動作モードを表します.
    """

    OFF = "電源OFF"
    STANDBY = "待機中"
    INITIALIZING = "初期化中"
    READY = "準備完了"
    RUNNING = "動作中"
    ERROR = "エラー状態"
    MAINTENANCE = "メンテナンス中"


class DeviceStateMachine:
    """デバイス制御用状態機械クラス.

    組み込みシステムでの制御ロジックに広く使用される状態機械パターンを実装したクラスです.
    各状態間の遷移を厳密に制御し、デバイスの安全な操作を保証します.

    このクラス全体を選択して /explain で詳細解析しよう！
    状態遷移の制約や安全性機能について詳しく質問してみて
    """

    def __init__(self, device_name: str = "Unknown Device") -> None:
        """デバイス状態機械を初期化する.

        Args:
        ----
            device_name (str): デバイスの名前.デフォルトは "Unknown Device"

        """
        self.device_name = device_name
        self.current_state = DeviceState.OFF
        self.previous_state = None
        self.error_message = None
        self.initialization_progress = 0

        # 状態履歴（デバッグ・診断用）
        self.state_history = []
        self.state_change_time = time.time()

        # 許可された状態遷移を定義（安全性確保）
        self.valid_transitions = {
            DeviceState.OFF: [DeviceState.STANDBY],
            DeviceState.STANDBY: [
                DeviceState.INITIALIZING,
                DeviceState.OFF,
                DeviceState.MAINTENANCE,
            ],
            DeviceState.INITIALIZING: [
                DeviceState.READY,
                DeviceState.ERROR,
                DeviceState.STANDBY,
            ],
            DeviceState.READY: [
                DeviceState.RUNNING,
                DeviceState.STANDBY,
                DeviceState.MAINTENANCE,
            ],
            DeviceState.RUNNING: [
                DeviceState.READY,
                DeviceState.ERROR,
                DeviceState.STANDBY,
            ],
            DeviceState.ERROR: [
                DeviceState.STANDBY,
                DeviceState.OFF,
                DeviceState.MAINTENANCE,
            ],
            DeviceState.MAINTENANCE: [DeviceState.STANDBY, DeviceState.OFF],
        }

        # 初期状態を履歴に記録
        self._record_state_change(DeviceState.OFF)

    def _transition_to(self, new_state: DeviceState, reason: str = "") -> None:
        """状態遷移を実行する（内部メソッド）.

        有効な状態遷移かどうかを検証し、状態を更新します.
        遷移が無効な場合は例外をスローします.

        Args:
        ----
            new_state (DeviceState): 遷移先の新しい状態
            reason (str, optional): 状態遷移の理由.デフォルトは空文字列

        Raises:
        ------
            ValueError: 無効な状態遷移が要求された場合

        この関数の安全性チェック機能を /explain で詳しく解析しよう

        """
        # 遷移の妥当性チェック
        if new_state not in self.valid_transitions[self.current_state]:
            valid_states = [
                state.value for state in self.valid_transitions[self.current_state]
            ]
            error_msg = (
                f"不正な状態遷移: {self.current_state.value} -> {new_state.value}\n"
                f"有効な遷移先: {valid_states}"
            )
            raise ValueError(error_msg)

        # 状態遷移を実行
        self.previous_state = self.current_state
        self.current_state = new_state

        # 履歴に記録
        self._record_state_change(new_state, reason)

        print(f"[{self.device_name}] {self.previous_state.value} -> {new_state.value}")
        if reason:
            print(f"  理由: {reason}")

    def _record_state_change(self, state: DeviceState, reason: str = "") -> None:
        """状態変更を履歴に記録する.

        Args:
        ----
            state (DeviceState): 記録する状態
            reason (str, optional): 状態変更の理由.デフォルトは空文字列

        """
        current_time = time.time()
        duration = current_time - self.state_change_time if self.state_history else 0

        self.state_history.append(
            {
                "timestamp": current_time,
                "state": state.value,
                "reason": reason,
                "duration_in_previous_state": duration,
            }
        )

        self.state_change_time = current_time

    def power_on(self) -> None:
        """デバイスの電源をオンにする.

        OFF -> STANDBY への状態遷移を行います.
        既に電源がオンの状態では例外をスローします.

        Raises
        ------
            ValueError: デバイスが既にOFF状態以外の場合

        """
        if self.current_state == DeviceState.OFF:
            self._transition_to(DeviceState.STANDBY, "電源投入")
            self.error_message = None
        else:
            error_msg = f"既に電源が入っています（現在: {self.current_state.value}）"
            raise ValueError(error_msg)

    def initialize(self) -> None:
        """デバイスの初期化プロセスを実行する.

        STANDBY -> INITIALIZING -> READY への状態遷移を行います.
        一連の初期化ステップを実行し、進捗状況を更新します.

        Raises
        ------
            ValueError: デバイスがSTANDBY状態でない場合

        """
        if self.current_state == DeviceState.STANDBY:
            self._transition_to(DeviceState.INITIALIZING, "初期化開始")

            # 初期化プロセスをシミュレート
            self.initialization_progress = 0
            initialization_steps = [
                "ハードウェア自己診断",
                "メモリテスト",
                "センサー校正",
                "通信インターフェース確認",
                "システム準備完了",
            ]

            for i, step in enumerate(initialization_steps):
                print(f"  初期化: {step}...")
                time.sleep(0.1)  # 実際の処理時間をシミュレート
                self.initialization_progress = int(
                    (i + 1) / len(initialization_steps) * 100
                )
                print(f"  進捗: {self.initialization_progress}%")

            self._transition_to(DeviceState.READY, "初期化完了")
        else:
            error_msg = f"初期化できない状態です（現在: {self.current_state.value}）"
            raise ValueError(error_msg)

    def start_operation(self) -> None:
        """デバイスの動作を開始する.

        READY -> RUNNING への状態遷移を行います.

        Raises
        ------
            ValueError: デバイスがREADY状態でない場合

        """
        if self.current_state == DeviceState.READY:
            self._transition_to(DeviceState.RUNNING, "動作開始")
        else:
            error_msg = f"動作開始できない状態です（現在: {self.current_state.value}）"
            raise ValueError(error_msg)

    def stop_operation(self) -> None:
        """デバイスの動作を停止する.

        RUNNING -> READY への状態遷移を行います.

        Raises
        ------
            ValueError: デバイスがRUNNING状態でない場合

        """
        if self.current_state == DeviceState.RUNNING:
            self._transition_to(DeviceState.READY, "動作停止")
        else:
            error_msg = f"動作停止できない状態です（現在: {self.current_state.value}）"
            raise ValueError(error_msg)

    def shutdown(self) -> None:
        """デバイスをシャットダウンする.

        現在の状態に応じて、適切な遷移を経て最終的に
        任意の状態 -> STANDBY -> OFF への状態遷移を行います.

        Note:
        ----
            - RUNNING状態の場合は先に動作停止します
            - 既にOFF状態の場合は何もしません

        """
        if self.current_state != DeviceState.OFF:
            if self.current_state == DeviceState.RUNNING:
                self.stop_operation()

            if self.current_state in [
                DeviceState.READY,
                DeviceState.ERROR,
                DeviceState.MAINTENANCE,
            ]:
                self._transition_to(DeviceState.STANDBY, "シャットダウン準備")

            if self.current_state == DeviceState.STANDBY:
                self._transition_to(DeviceState.OFF, "シャットダウン完了")

    def simulate_error(self, error_msg: str) -> None:
        """エラー状態をシミュレートする.

        動作中の状態からERROR状態への遷移を行います.

        Args:
        ----
            error_msg (str): エラーメッセージ

        Raises:
        ------
            ValueError: 適切な状態（動作中状態）でない場合

        """
        if self.current_state in [
            DeviceState.INITIALIZING,
            DeviceState.READY,
            DeviceState.RUNNING,
        ]:
            self.error_message = error_msg
            self._transition_to(DeviceState.ERROR, f"エラー発生: {error_msg}")
        else:
            error_msg = f"エラーシミュレートできない状態です（現在: {self.current_state.value}）"
            raise ValueError(error_msg)

    def recover_from_error(self) -> None:
        """エラー状態からの回復を行う.

        ERROR -> STANDBY への状態遷移を行います.

        Raises
        ------
            ValueError: デバイスがERROR状態でない場合

        """
        if self.current_state == DeviceState.ERROR:
            self.error_message = None
            self._transition_to(DeviceState.STANDBY, "エラー回復")
        else:
            error_msg = f"エラー状態ではありません（現在: {self.current_state.value}）"
            raise ValueError(error_msg)

    def enter_maintenance_mode(self) -> None:
        """メンテナンスモードに入る.

        STANDBY/READY -> MAINTENANCE への状態遷移を行います.

        Raises
        ------
            ValueError: デバイスがSTANDBYまたはREADY状態でない場合

        """
        if self.current_state in [DeviceState.STANDBY, DeviceState.READY]:
            self._transition_to(DeviceState.MAINTENANCE, "メンテナンスモード開始")
        else:
            error_msg = f"メンテナンスモードに入れない状態です（現在: {self.current_state.value}）"
            raise ValueError(error_msg)

    def exit_maintenance_mode(self) -> None:
        """メンテナンスモードから退出する.

        MAINTENANCE -> STANDBY への状態遷移を行います.

        Raises
        ------
            ValueError: デバイスがMAINTENANCE状態でない場合

        """
        if self.current_state == DeviceState.MAINTENANCE:
            self._transition_to(DeviceState.STANDBY, "メンテナンスモード終了")
        else:
            error_msg = (
                f"メンテナンスモードではありません（現在: {self.current_state.value}）"
            )
            raise ValueError(error_msg)

    def get_current_state(self) -> str:
        """現在の状態を文字列として取得する.

        Returns
        -------
            str: 現在のデバイス状態の文字列表現

        """
        return self.current_state.value

    def get_valid_transitions(self) -> List[str]:
        """現在の状態から可能な遷移先の一覧を取得する.

        Returns
        -------
            List[str]: 遷移可能な状態名のリスト

        """
        return [state.value for state in self.valid_transitions[self.current_state]]

    def get_state_history(self) -> List[dict]:
        """状態変更の履歴を取得する.

        Returns
        -------
            List[dict]: 状態変更履歴の辞書リスト

        """
        return self.state_history.copy()

    def get_diagnostics(self) -> dict:
        """デバイスの診断情報を取得する.

        現在の状態、エラーメッセージ、初期化の進捗など
        デバイスの詳細な診断情報を取得します.

        Returns
        -------
            dict: 診断情報を含む辞書

        """
        return {
            "device_name": self.device_name,
            "current_state": self.current_state.value,
            "previous_state": (
                self.previous_state.value if self.previous_state else None
            ),
            "error_message": self.error_message,
            "initialization_progress": self.initialization_progress,
            "total_state_changes": len(self.state_history),
            "uptime_seconds": (
                time.time() - self.state_history[0]["timestamp"]
                if self.state_history
                else 0
            ),
            "valid_next_states": self.get_valid_transitions(),
        }


def test_device_state_machine() -> None:
    """デバイス状態機械の機能テストを実行する.

    様々な操作シーケンスを実行し、状態機械の動作を検証します.
    正常シーケンス、エラー処理、メンテナンスモードなどをテストします.
    """
    print("\n⚙️ === デバイス状態機械動作テスト ===")

    # テストデバイスを作成
    device = DeviceStateMachine("温度センサーモジュール")

    print(f"🔌 初期状態: {device.get_current_state()}")
    print(f"   可能な操作: {device.get_valid_transitions()}")

    try:
        # 正常な起動シーケンス
        print("\n🚀 === 正常起動シーケンス ===")
        device.power_on()
        print(f"   状態: {device.get_current_state()}")

        device.initialize()
        print(f"   状態: {device.get_current_state()}")

        device.start_operation()
        print(f"   状態: {device.get_current_state()}")

        # 動作中の状態確認
        time.sleep(0.5)
        device.stop_operation()
        print(f"   動作停止後: {device.get_current_state()}")

        # エラーシミュレーション
        print("\n⚠️ === エラーハンドリングテスト ===")
        device.start_operation()
        device.simulate_error("センサー通信タイムアウト")
        print(f"   エラー後: {device.get_current_state()}")

        device.recover_from_error()
        print(f"   回復後: {device.get_current_state()}")

        # メンテナンスモードテスト
        print("\n🔧 === メンテナンスモードテスト ===")
        device.enter_maintenance_mode()
        print(f"   メンテナンス中: {device.get_current_state()}")

        device.exit_maintenance_mode()
        print(f"   メンテナンス終了: {device.get_current_state()}")

        # 診断情報表示
        print("\n📋 === 診断情報 ===")
        diagnostics = device.get_diagnostics()
        for key, value in diagnostics.items():
            if key == "uptime_seconds":
                print(f"  {key}: {value:.2f}秒")
            else:
                print(f"  {key}: {value}")

        # 状態履歴表示
        print("\n📚 === 状態変更履歴 ===")
        for i, entry in enumerate(device.get_state_history()):
            print(f"  {i + 1:2d}. {entry['state']:12s} | 理由: {entry['reason']}")
            if i > 0:
                print(f"      継続時間: {entry['duration_in_previous_state']:.2f}秒")

        # 不正操作テスト
        print("\n❌ === 不正操作テスト ===")
        try:
            device.start_operation()  # READYからRUNNINGは有効
            device.initialize()  # RUNNINGからINITIALIZINGは無効
        except ValueError as e:
            print(f"   期待通りエラー: {e}")

        # 最終的にシャットダウン
        print("\n🔌 === シャットダウン ===")
        device.shutdown()
        print(f"   最終状態: {device.get_current_state()}")

    except ValueError as e:
        print(f"エラー発生: {e}")


if __name__ == "__main__":
    print("🎯 GitHub Copilot演習2: /explainコマンドでコード理解 - 状態機械パターン")
    print("=" * 70)

    print("\n📝 /explainコマンドの効果的な使い方:")
    print("1. 上記のDeviceStateMachineクラス全体を選択")
    print("2. Copilot Chat を開く（Ctrl+Shift+I）")
    print("3. '/explain' と入力してEnter")
    print("4. 詳しい解説を確認し理解を深める")

    print("\n🚀 演習の実行:")
    test_device_state_machine()

    print("\n✅ 状態機械パターン演習完了!")
    print(
        "クラス全体や特定のメソッドを選択して /explain で詳しい解説を確認してみてください！"
    )
