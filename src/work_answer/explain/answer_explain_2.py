# ======================================================================
# GitHub Copilot演習2: /explainコマンドでコード理解を深めよう！（移動平均フィルター）
# ======================================================================
"""GitHub Copilotの/explainコマンドを使ってコードの理解を深める演習です.

🎯 この演習の目標:
1. /explainコマンドの基本的な使い方をマスター
2. 複雑なアルゴリズムの動作原理を理解する力を身につける
3. 組み込み開発でよく使われるパターンを学習
4. コードレビューや設計に活用できるスキルを習得

📝 /explainコマンドの使い方:
1. 理解したいコードを選択（マウスドラッグまたはCtrl+A）
2. GitHub Copilot Chatを開く（Ctrl+Shift+I）
3. チャット欄に「/explain」と入力してEnter
4. 日本語での詳しい解説を確認

📝 実行方法（コマンドライン）:
# 移動平均フィルタのテスト実行
python -c "from explain_moving_average_filter import test_moving_average_filter; test_moving_average_filter()"

# アダプティブ移動平均フィルタの使用例
python -c "
from explain_moving_average_filter import AdaptiveMovingAverageFilter
filter = AdaptiveMovingAverageFilter(5)
sensor_data = [10.2, 12.1, 15.3, 18.7, 20.1, 22.4, 25.0, 23.1, 21.5, 19.8]
filtered_data = [filter.add_sample(x) for x in sensor_data]
print('元データ:', [round(x, 1) for x in sensor_data])
print('フィルタ後:', [round(x, 1) for x in filtered_data])
"
"""

from collections import deque
from typing import Optional

# =============================================================================
# 例題1: データフィルタリング - 移動平均フィルタ
# =============================================================================
"""
【/explainコマンド演習 - 例題1】
センサーデータのノイズ除去に使用される移動平均フィルタの実装です.
組み込みシステムでリアルタイムデータ処理によく使われます.

【学習の流れ】
1. 以下のMovingAverageFilterクラス全体を選択（Ctrl+A）
2. Copilot Chat で「/explain」を実行
3. アルゴリズムの動作原理とデータ構造を理解

【Copilotチャットで追加質問してみよう】
「このフィルタの計算量とメモリ使用量は？」
「ノイズ除去の効果と遅延のトレードオフは？」
「組み込みシステムでの実装時の最適化方法は？」
「他のフィルタリング手法との比較を教えて」
"""


class MovingAverageFilter:
    """移動平均フィルタクラス.

    センサーデータのノイズ除去とスムージングに使用する移動平均フィルタを実装します.
    固定長のウィンドウに対して効率的に平均を計算し、O(1)の計算複雑性を実現します.

    このクラス全体を選択して /explain で詳細解析してみましょう！
    アルゴリズムの効率性やメモリ管理について質問してください
    """

    def __init__(self, window_size: int) -> None:
        """移動平均フィルタを初期化する.

        Args:
        ----
            window_size: 移動平均の窓サイズ（サンプル数）

        """
        if window_size <= 0:
            raise ValueError("Window size must be positive")

        self.window_size = window_size
        self.buffer = deque(maxlen=window_size)  # 固定長リングバッファ
        self.sum = 0.0  # 効率的な合計値管理
        self.sample_count = 0

    def add_sample(self, value: float) -> float:
        """新しいサンプル値を追加し、移動平均を計算する.

        この関数の効率的な実装について /explain で詳しく聞いてみよう！
        O(1)の計算量を実現する仕組みを理解しよう

        Args:
        ----
            value: 新しいセンサー値

        Returns:
        -------
            現在の移動平均値

        """
        # バッファが満杯の場合、古い値を減算
        if len(self.buffer) == self.window_size:
            old_value = self.buffer[0]
            self.sum -= old_value

        # 新しい値を追加
        self.buffer.append(value)
        self.sum += value
        self.sample_count += 1

        # 移動平均を計算して返す
        return self.sum / len(self.buffer)

    def get_current_average(self) -> Optional[float]:
        """現在の移動平均値を取得する（データを追加せずに）.

        Returns
        -------
            Optional[float]: バッファに値がある場合は移動平均値、空の場合はNone

        """
        if len(self.buffer) == 0:
            return None
        return self.sum / len(self.buffer)

    def reset(self) -> None:
        """フィルタの状態をリセットする.

        バッファをクリアし、合計値とサンプルカウントを0に戻します.
        """
        self.buffer.clear()
        self.sum = 0.0
        self.sample_count = 0

    def is_stabilized(self) -> bool:
        """窓が満杯になって安定状態かを判定する.

        Returns
        -------
            bool: ウィンドウが完全に埋まっている場合はTrue、それ以外はFalse

        """
        return len(self.buffer) == self.window_size

    def get_statistics(self) -> dict:
        """フィルタの統計情報を取得する.

        Returns
        -------
            dict: ウィンドウサイズ、現在のサンプル数、処理済みサンプル数などの統計情報を含む辞書

        """
        return {
            "window_size": self.window_size,
            "current_samples": len(self.buffer),
            "total_samples_processed": self.sample_count,
            "current_average": self.get_current_average(),
            "is_stabilized": self.is_stabilized(),
        }


class AdaptiveMovingAverageFilter(MovingAverageFilter):
    """適応型移動平均フィルタクラス.

    ノイズレベル（分散）に応じてウィンドウサイズを自動調整する拡張移動平均フィルタです.
    ノイズが多い場合は窓サイズを大きくしてスムージングを強化し、
    ノイズが少ない場合は窓サイズを小さくして応答性を向上させます.

    このクラスも /explain で解析してみよう！
    適応アルゴリズムの仕組みについて詳しく質問
    """

    def __init__(
        self, initial_window_size: int, min_window: int = 3, max_window: int = 20
    ) -> None:
        """適応型移動平均フィルタを初期化する.

        Args:
        ----
            initial_window_size (int): 初期ウィンドウサイズ
            min_window (int, optional): 最小ウィンドウサイズ.デフォルトは3
            max_window (int, optional): 最大ウィンドウサイズ.デフォルトは20

        """
        super().__init__(initial_window_size)
        self.min_window = min_window
        self.max_window = max_window
        self.noise_threshold = 2.0
        self.recent_variance = 0.0

    def add_sample(self, value: float) -> float:
        """新しいサンプル値を追加し、分散を監視して窓サイズを調整する.

        データの分散（ノイズレベル）に基づいて、ウィンドウサイズを
        動的に調整しながら移動平均を計算します.

        Args:
        ----
            value (float): 新しいセンサー値

        Returns:
        -------
            float: 現在の移動平均値

        """
        # 基本の移動平均を計算
        avg = super().add_sample(value)

        # 分散を計算（ノイズレベルの指標）
        if len(self.buffer) >= 3:
            variance = sum((x - avg) ** 2 for x in self.buffer) / len(self.buffer)
            self.recent_variance = variance

            # ノイズが多い場合は窓サイズを大きく（スムージング強化）
            if variance > self.noise_threshold:
                new_size = min(self.window_size + 1, self.max_window)
            # ノイズが少ない場合は窓サイズを小さく（応答性向上）
            else:
                new_size = max(self.window_size - 1, self.min_window)

            # 窓サイズ変更が必要な場合
            if new_size != self.window_size:
                self._resize_window(new_size)

        return avg

    def _resize_window(self, new_size: int) -> None:
        """窓サイズを動的に変更する.

        Args:
        ----
            new_size (int): 新しいウィンドウサイズ

        Note:
        ----
            - バッファの内容を保持したまま、サイズのみを変更します
            - 縮小時は最新のデータを保持し、古いデータを破棄します

        """
        # 新しいバッファを作成
        new_buffer = deque(maxlen=new_size)

        # 既存データから必要分をコピー
        copy_count = min(len(self.buffer), new_size)
        if copy_count > 0:
            # 最新のデータから指定数分を取得
            recent_data = list(self.buffer)[-copy_count:]
            new_buffer.extend(recent_data)

        # フィルタを更新
        self.window_size = new_size
        self.buffer = new_buffer
        self.sum = sum(self.buffer)


def test_moving_average_filter() -> None:
    """移動平均フィルタの機能テストを実行する.

    基本的な移動平均フィルタと適応型移動平均フィルタの動作をテストし、
    異なるデータパターンでのフィルタリング効果を表示します.
    """
    print("🌊 === 移動平均フィルタ動作テスト ===")

    # 基本的な移動平均フィルタ
    print("\n📊 基本移動平均フィルタ（窓サイズ=5）:")
    filter = MovingAverageFilter(5)

    # シミュレートされたセンサーデータ（ノイズ含む）
    sensor_readings = [
        10.0,
        10.2,
        12.1,
        9.8,
        11.5,  # 初期の安定期
        15.3,
        14.9,
        15.1,
        18.7,
        20.1,  # 上昇トレンド
        22.4,
        25.0,
        23.1,
        21.5,
        19.8,  # ピーク後下降
        18.2,
        17.9,
        18.1,
        17.8,
        18.0,  # 再安定
    ]

    print("時刻 | 生データ | フィルタ後 | 状態")
    print("-" * 45)

    for i, reading in enumerate(sensor_readings):
        filtered = filter.add_sample(reading)
        status = "安定" if filter.is_stabilized() else "収束中"
        print(f"{i+1:3d}  | {reading:6.1f}  | {filtered:8.2f}  | {status}")

    # 統計情報表示
    stats = filter.get_statistics()
    print("\n📈 フィルタ統計:")
    print(f"  窓サイズ: {stats['window_size']}")
    print(f"  処理済みサンプル数: {stats['total_samples_processed']}")
    print(f"  最終平均値: {stats['current_average']:.2f}")

    # 適応型フィルタのテスト
    print("\n🔄 適応型移動平均フィルタ:")
    adaptive_filter = AdaptiveMovingAverageFilter(5, min_window=3, max_window=10)

    # ノイズレベルが変化するデータ
    noisy_data = [
        10.0,
        10.1,
        10.2,  # 低ノイズ
        15.0,
        12.0,
        18.0,
        8.0,
        22.0,  # 高ノイズ
        20.0,
        20.1,
        19.9,
        20.2,
        19.8,  # 再び低ノイズ
    ]

    print("サンプル | 生データ | フィルタ後 | 窓サイズ | 分散")
    print("-" * 55)

    for i, value in enumerate(noisy_data):
        filtered = adaptive_filter.add_sample(value)
        print(
            f"{i+1:6d}   | {value:6.1f}  | {filtered:8.2f}  | {adaptive_filter.window_size:6d}   | {adaptive_filter.recent_variance:.2f}"
        )


if __name__ == "__main__":
    print("🎯 GitHub Copilot演習2: /explainコマンドでコード理解 - 移動平均フィルタ")
    print("=" * 70)

    print("\n📝 /explainコマンドの効果的な使い方:")
    print("1. 上記のMovingAverageFilterクラス全体を選択")
    print("2. Copilot Chat を開く（Ctrl+Shift+I）")
    print("3. '/explain' と入力してEnter")
    print("4. 詳しい解説を確認し理解を深める")

    print("\n🚀 演習の実行:")
    test_moving_average_filter()

    print("\n✅ 移動平均フィルタ演習完了!")
    print("クラス全体を選択して /explain で詳しい解説を確認してみてください！")
