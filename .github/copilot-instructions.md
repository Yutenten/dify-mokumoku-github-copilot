# GitHub Copilot Instructions

## 重要：プロジェクトの修正ガイドライン

### 絶対に修正してはいけないファイル
- **pyproject.toml**: このファイルの変更はプロジェクト全体のルールを破壊する可能性があります. 指示がない限り修正しないでください.

### プロジェクトのLintルールセット (pyproject.toml)
```toml
[tool.ruff.lint]
# 必須ルールを広めに取り、欠落 docstring・例外 msg・Pytest も検出
select = [
  "E",   # pycodestyle
  "F",   # pyflakes
  "I",   # isort互換
  "B",   # bugbear
  "D",   # docstring
  "EM",  # errmsg
  "PT",  # pytest-style
  "ANN"  # annotations
]

# # 例外的に緩めるルール
ignore = [
    "D104",  # モジュール docstring の前後に空行を強制するルールを無効化
    "D105",  # マジックメソッド（__init__ など）の docstring がなくても OK にする
    "D203",  # クラス docstring の前後に空行を強制するルールを無効化
    "D213",  # 複数行 docstring の要約を 2 行目から始めるルールを無効化
    "D100",  # 公開モジュールに docstring が無くても警告しない
    "D400",  # docstringの始めに、ピリオドを入れるルールを無効化
    "E501",  # 行長（デフォルトは 88 文字）超過を許容する
    "EM101", # エラーメッセージのフォーマットを許容する
]
```

### 既知のリンターエラーと修正方法
以下を実行して、lint エラーを確認してください:
```bash
python -m ruff check .
```

以下のエラーがfile_manager.pyで検出されました：

1. **D415**: docstringの最初の行がピリオド(.)で終わっていない
   - 例: `"""ファイル操作を管理するためのクラス."""` → 日本語の「.」が使われていますが、ASCIIの「.」が必要
   - 修正方法: 日本語の句点の後にASCIIピリオド「.」を追加する

2. **D413**: セクション後に空行がない
   - 例: `Attributes:` や `Returns:` などの後に空行が必要
   - 修正方法: 各セクションヘッダーの後に空行を追加する

3. **F401**: 使用されていないインポートがある
   - 例: `from urllib.error import URLError` が使われていない
   - 修正方法: 未使用のインポートを削除する

4. **ANN401**: パラメータや変数の型に `Any` を使用している
   - 例: `def method(data: Any) -> None:`
   - 修正方法: できる限り具体的な型を指定する（`str`、`int`、`Union[str, int]` など）

### 型アノテーションの修正について

#### 1. 古い型アノテーション記法を最新の記法に更新
- Python 3.9以降では標準型のジェネリクスに直接サブスクリプション構文が使えます
- 修正例:
  ```python
  # 修正前
  from typing import List, Dict, Union, Optional
  
  def func(a: List[str]) -> Dict[str, Optional[int]]:
      x: Union[str, int] = 1
  
  # 修正後
  def func(a: list[str]) -> dict[str, int | None]:
      x: str | int = 1
  ```

#### 2. 動的型アノテーション（`Any`）の回避
- Ruffリンターの `ANN401` ルールにより、パラメータや返り値の型に `Any` を使用するべきではありません
- 修正例:
  ```python
  # 修正前
  from typing import Any
  
  def process_data(data: Any) -> Any:
      return data
  
  # 修正後
  from typing import Union
  
  def process_data(data: str | int | float) -> str | int | float:
      return data
  ```

#### 3. データ構造における型アノテーションの改善
- コレクション内のデータ型も可能な限り具体的に指定します
- 修正例:
  ```python
  # 修正前
  from typing import Any, Dict, List
  
  result: Dict[str, List[Any]] = {"data": [1, "text", True]}
  
  # 修正後
  result: dict[str, list[str | int | bool]] = {"data": [1, "text", True]}
  ```

#### 4. 複合型の定義
- 複雑な型や頻繁に使用する型は変数として定義します
- 修正例:
  ```python
  from typing import Union
  
  # 比較可能な値の型を定義
  CompValue = Union[int, float]  # Python 3.10以降では `CompValue = int | float`
  
  def compare_values(a: CompValue, b: CompValue) -> bool:
      return a > b
  ```

### 特定のファイル修正事例

#### data_structures.py の修正ポイント
1. **未使用のインポートを削除**
   - `from typing import Any, Dict, List` → `from typing import Optional, Union`

2. **具体的な型アノテーションを使用**
   - `Any` → `str`, `int`, `CompValue` などの具体的な型に変更
   - 二分探索木の値の型として `CompValue = Union[int, float]` を定義

3. **コレクション型の型アノテーションを更新**
   - `List[Any]` → `list[CompValue]` や `list[str | int]`
   - `Dict[Any, List[Any]]` → `dict[str | int, list[str | int]]`

4. **比較可能性を考慮した型アノテーション**
   - 比較演算子を使う場合は、その型が実際に比較可能であることを確認
   - 例: `BinarySearchTree` の `insert` メソッドや `search` メソッドでは `CompValue` 型を使用

### リンターエラーの対応
- リンターの自動修正機能（`--fix`, `--unsafe-fixes`）は使用しないでください
  - 特に日本語docstringを含むファイルでは深刻なバグの原因になります
- 代わりに、以下の手順で手動修正を行ってください：
  1. リンターでエラーを確認する
  2. エラーの種類（型エラー、docstring形式、未使用インポートなど）を特定する
  3. 手動でコードを修正する

### 型エラーの修正について
- 型エラーを見つけた場合は、Pythonの最新の型ヒント記法に従って修正する
- 例えば：
  - `List[str]` → `list[str]` (Python 3.9+)
  - `Dict[str, Any]` → `dict[str, Any]` (Python 3.9+)
  - `Optional[int]` → `int | None` (Python 3.10+)
  - `Union[str, int]` → `str | int` (Python 3.10+)
  - 適切な型ヒントが不明な場合は、より一般的な型または `Any` を使用する

- file_manager.pyの型修正例:
  ```python
  # 修正前
  from typing import List
  def find_files(self, pattern: str) -> List[str]:
      # ...
  
  # 修正後
  from typing import list  # Python 3.9以上ではインポート不要
  def find_files(self, pattern: str) -> list[str]:
      # ...
  ```

### リンターを実行する正しい方法
```bash
# エラーチェックのみ（修正なし）
docker exec -w /workspace [CONTAINER_ID] /root/.rye/self/bin/ruff check src/answer/edit_mode/docstring/[ファイル名]
```

### 今後の修正について
- 新しいリントエラーが見つかった場合は、必ずこのファイル（copilot-instructions.md）に追加してください
- エラーの種類、修正方法、具体例を記載し、同じエラーが繰り返されないようにしてください
- 特に日本語のdocstringを含むファイルの修正は慎重に行ってください
- 自動修正コマンド（`--fix`, `--unsafe-fixes`）は絶対に使用しないでください

コードの品質を維持しながら、プロジェクトのルールを尊重して修正を行ってください.

## コミットメッセージのルール: Conventional Commits

このプロジェクトでは、コミットメッセージに「Conventional Commits 1.0.0」の規約を採用しています。
明示的なコミット履歴を作成するための簡単なルールを提供し、自動化ツールとの連携を容易にします。

### コミットメッセージの基本構造

```
<型>[任意 スコープ]: <タイトル>

[任意 本文]

[任意 フッター]
```

### コミットの型（必須）

- **fix**: コードベースのバグ修正（SemVer の PATCH に相当）
- **feat**: 新機能の追加（SemVer の MINOR に相当）
- **BREAKING CHANGE**: API の破壊的変更（SemVer の MAJOR に相当）
  - フッターに `BREAKING CHANGE: ` を記述するか
  - 型/スコープの直後に `!` を追加（例: `feat!:` または `feat(api)!:`）

### その他の型（推奨）

- **build**: ビルドシステムや外部依存関係に関する変更
- **chore**: その他の変更（ソースやテストの変更を含まない）
- **ci**: CI設定ファイルとスクリプトの変更
- **docs**: ドキュメントのみの変更
- **style**: コードの意味に影響しない変更（フォーマット、セミコロンの欠落など）
- **refactor**: バグ修正でも機能追加でもないコード変更
- **perf**: パフォーマンスを向上させるコード変更
- **test**: 不足しているテストの追加や既存のテストの修正

### スコープ（任意）

コミットの型に追加の文脈情報として、スコープを追加できます：
```
feat(parser): 配列を解析する機能を追加
```

### コミットメッセージの例

#### 基本的な機能追加
```
feat: ユーザー認証機能を追加
```

#### スコープ付きバグ修正
```
fix(api): リクエスト競合を防止

リクエストIDと最新リクエストへの参照を導入。
最新のリクエスト以外の受信応答を破棄する。

レースの問題を緩和するために使用されていたタイムアウトを削除（現在は不要）。

Refs: #123
```

#### 破壊的変更を含むコミット
```
feat!: 製品出荷時に顧客にメールを送信する

BREAKING CHANGE: 顧客通知システムが完全に刷新され、以前のAPIは使用できなくなりました
```

#### メンテナンス作業
```
chore: Node 6のサポートを終了

BREAKING CHANGE: Node 6で利用できないJavaScript機能を使用
```

### 参考情報
詳細な仕様と説明は公式ウェブサイトで確認できます: https://www.conventionalcommits.org/ja/
