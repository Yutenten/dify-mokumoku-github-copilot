import pytest


@pytest.fixture
def sample_data() -> dict:
    """テスト用のサンプルデータを提供するフィクスチャ."""
    return {
        "numbers": [1, 2, 3, 4, 5],
        "strings": ["apple", "banana", "cherry"],
        "mapping": {"a": 1, "b": 2, "c": 3},
    }


def test_with_fixture(sample_data: dict) -> None:
    """フィクスチャを使用したテスト."""
    assert len(sample_data["numbers"]) == 5
    assert "banana" in sample_data["strings"]
    assert sample_data["mapping"]["b"] == 2
