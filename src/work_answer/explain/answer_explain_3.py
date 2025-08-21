# =============================================================================
# GitHub Copilot /explain演習1: 謎のデータ処理アルゴリズム
# Visual Studio 2022 Python Interactive Window対応版
# =============================================================================

from collections import deque

# 📚 演習の目標: このクラスが何をしているか /explain で解明してください！
# 📝 使い方: 以下のクラス全体を選択 → Ctrl+Shift+I → /explain と入力


# =============================================================================
# 謎のデータ処理クラス（このクラス全体を選択して /explain してください）
# =============================================================================
class DataProcessor:
    """謎のデータ処理クラス.

    このクラスが何をしているかは /explain で解明してください！
    処理内容とアルゴリズムを分析してみましょう.
    """

    def __init__(self, capacity: int) -> None:
        """データプロセッサを初期化する.

        Args:
        ----
            capacity (int): プロセッサの容量（格納できるアイテム数）

        """
        self.capacity = capacity
        self.container = deque(maxlen=capacity)
        self.accumulator = 0.0
        self.counter = 0

    def feed(self, item: float) -> float:
        """新しいアイテムを追加し、処理結果を返す.

        Args:
        ----
            item (float): 追加する数値

        Returns:
        -------
            float: 処理結果の値

        """
        if len(self.container) == self.capacity:
            self.accumulator -= self.container[0]
        self.container.append(item)
        self.accumulator += item
        self.counter += 1
        return self.accumulator / len(self.container)

    def get_state(self) -> dict[str, int]:
        """現在の状態情報を取得する.

        Returns
        -------
            dict: プロセッサの現在状態を表す辞書

        """
        return {
            "capacity": self.capacity,
            "current_items": len(self.container),
            "total_processed": self.counter,
        }

    def reset(self) -> None:
        """プロセッサの状態をリセットする.

        コンテナをクリアし、アキュムレータとカウンターを0に戻します.
        """
        self.container.clear()
        self.accumulator = 0.0
        self.counter = 0


# =============================================================================
# テスト実行（何が起きているか観察してください）
# =============================================================================
# NOTE: テスト実行の開始
print("🎯 GitHub Copilot /explain演習1開始")
print("=" * 40)
print("謎のアルゴリズムをテスト中...")
processor = DataProcessor(5)

# NOTE: テスト用のデータを準備
input_sequence = [15.2, 18.7, 12.3, 20.1, 16.8, 14.5, 19.2, 11.9, 17.6, 13.4]
print("入力値 | 出力値")
print("-" * 20)

# NOTE: 各入力値をプロセッサに与えて結果を確認
for value in input_sequence:
    result = processor.feed(value)
print(f" {value:5.1f} | {result:6.2f}")

# NOTE: 最終的な処理状況を表示
state_info = processor.get_state()
print(f"\n処理状況: {state_info}")
print("")
print("=" * 40)
print("✅ テスト完了!")
print("")

# NOTE: 説明と演習の指示
print("🤔 このアルゴリズムは何をしているでしょうか？")
print("📝 GitHub Copilot /explain で解明してください:")
print("1. DataProcessor クラス全体を選択")
print("2. Ctrl+Shift+I でCopilot Chatを開く")
print("3. '/explain' と入力してEnter")
print("4. アルゴリズムの正体と仕組みを確認")
print("")
print("💡 追加で聞いてみると良い質問:")
print("- このアルゴリズムの時間計算量は？")
print("- なぜこの実装が効率的なのか？")
print("- 実世界ではどんな場面で使われるか？")
