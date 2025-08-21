# ======================================================================
# GitHub Copilot演習3: /explainコマンドでコード理解を深めよう！
# ======================================================================


from collections import deque


class DataProcessor:
    """謎のデータ処理クラス - 何をしているかは /explain で解明してください."""

    def __init__(self, capacity: int) -> None:  # noqa: D107
        self.capacity = capacity
        self.container = deque(maxlen=capacity)
        self.accumulator = 0.0
        self.counter = 0

    def feed(self, item: float) -> float:  # noqa: D102
        if len(self.container) == self.capacity:
            self.accumulator -= self.container[0]
        self.container.append(item)
        self.accumulator += item
        self.counter += 1
        return self.accumulator / len(self.container)

    def get_state(self) -> dict[str, int]:  # noqa: D102
        return {
            "capacity": self.capacity,
            "current_items": len(self.container),
            "total_processed": self.counter,
        }

    def reset(self) -> None:  # noqa: D102
        self.container.clear()
        self.accumulator = 0.0
        self.counter = 0


print("=" * 40)
print("謎のアルゴリズムをテスト中...")
processor = DataProcessor(5)
input_sequence = [15.2, 18.7, 12.3, 20.1, 16.8, 14.5, 19.2, 11.9, 17.6, 13.4]
print("入力値 | 出力値")
print("-" * 20)
for value in input_sequence:
    result = processor.feed(value)
    print(f" {value:5.1f} | {result:6.2f}")
state_info = processor.get_state()
print(f"\n処理状況: {state_info}")
print("")
print("=" * 40)
print("✅ テスト完了!")
print("3. '/explain' を使ってCopilotに聞いてみよう！")
