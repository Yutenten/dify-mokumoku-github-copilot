# ======================================================================
# GitHub Copilot演習2: /explainコマンドでコード理解を深めよう！
# ======================================================================


from collections import deque
from typing import Optional


class MovingAverageFilter:  # noqa: D101
    def __init__(self, window_size: int) -> None:  # noqa: D107
        if window_size <= 0:
            raise ValueError("Window size must be positive")

        self.window_size = window_size
        self.buffer = deque(maxlen=window_size)
        self.sum = 0.0
        self.sample_count = 0

    def add_sample(self, value: float) -> float:  # noqa: D102
        if len(self.buffer) == self.window_size:
            old_value = self.buffer[0]
            self.sum -= old_value

        self.buffer.append(value)
        self.sum += value
        self.sample_count += 1

        return self.sum / len(self.buffer)

    def get_current_average(self) -> Optional[float]:  # noqa: D102
        if len(self.buffer) == 0:
            return None
        return self.sum / len(self.buffer)

    def reset(self) -> None:  # noqa: D102
        self.buffer.clear()
        self.sum = 0.0
        self.sample_count = 0

    def is_stabilized(self) -> bool:  # noqa: D102
        return len(self.buffer) == self.window_size

    def get_statistics(self) -> dict:  # noqa: D102
        return {
            "window_size": self.window_size,
            "current_samples": len(self.buffer),
            "total_samples_processed": self.sample_count,
            "current_average": self.get_current_average(),
            "is_stabilized": self.is_stabilized(),
        }


class AdaptiveMovingAverageFilter(MovingAverageFilter):  # noqa: D101
    def __init__(
        self, initial_window_size: int, min_window: int = 3, max_window: int = 20
    ) -> None:
        """初期化メソッド."""
        super().__init__(initial_window_size)
        self.min_window = min_window
        self.max_window = max_window
        self.noise_threshold = 2.0
        self.recent_variance = 0.0

    def add_sample(self, value: float) -> float:  # noqa: D102
        avg = super().add_sample(value)

        if len(self.buffer) >= 3:
            variance = sum((x - avg) ** 2 for x in self.buffer) / len(self.buffer)
            self.recent_variance = variance

            if variance > self.noise_threshold:
                new_size = min(self.window_size + 1, self.max_window)
            else:
                new_size = max(self.window_size - 1, self.min_window)

            if new_size != self.window_size:
                self._resize_window(new_size)

        return avg

    def _resize_window(self, new_size: int) -> None:  # noqa: D102
        new_buffer = deque(maxlen=new_size)

        copy_count = min(len(self.buffer), new_size)
        if copy_count > 0:
            recent_data = list(self.buffer)[-copy_count:]
            new_buffer.extend(recent_data)

        self.window_size = new_size
        self.buffer = new_buffer
        self.sum = sum(self.buffer)


def test_moving_average_filter() -> None:  # noqa: D103
    filter = MovingAverageFilter(5)

    sensor_readings = [
        10.0,
        10.2,
        12.1,
        9.8,
        11.5,
        15.3,
        14.9,
        15.1,
        18.7,
        20.1,
        22.4,
        25.0,
        23.1,
        21.5,
        19.8,
        18.2,
        17.9,
        18.1,
        17.8,
        18.0,
    ]

    for i, reading in enumerate(sensor_readings):
        filtered = filter.add_sample(reading)
        status = "安定" if filter.is_stabilized() else "収束中"
        print(f"{i + 1:3d}  | {reading:6.1f}  | {filtered:8.2f}  | {status}")

    stats = filter.get_statistics()  # noqa: F841

    adaptive_filter = AdaptiveMovingAverageFilter(5, min_window=3, max_window=10)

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
            f"{i + 1:6d}   | {value:6.1f}  | {filtered:8.2f}  | {adaptive_filter.window_size:6d}   | {adaptive_filter.recent_variance:.2f}"
        )


if __name__ == "__main__":
    test_moving_average_filter()
