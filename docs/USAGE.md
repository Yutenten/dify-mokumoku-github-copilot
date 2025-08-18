# NRI研修・演習問題開発ガイド — 環境構築から演習作成まで

このリポジトリは、**NRI様向けAI Native開発研修の演習問題を作成・実行するための開発環境テンプレート**です。  
演習問題作成者が最短でスタートできるよう、Docker と Rye を使った標準化された環境を提供します。

---

## 🚀 環境構築手順（推奨順）

### 🥇 **方法1: GitHub Codespaces（最も推奨）**

**※演習問題作成後は必ずCodespacesでも動作確認してください**

1. リポジトリのページで「**Code**」ボタン → 「**Codespaces**」タブを選択
2. 「**Create codespace on main**」をクリック
3. 自動的にブラウザ上でVS Code環境が起動（初回は数分）
4. 環境確認：
   ```bash
   python --version    # Python 3.12.x
   rye --version       # Rye がインストール済み
   rye run lint        # Ruff による Lint チェック
   ```

### 🥈 **方法2: Dev Container（ローカル）**

**前提条件:**
- Docker Desktop または [OrbStack](https://orbstack.dev)
- VS Code または [Cursor](https://www.cursor.so/) + Dev Containers拡張機能

**手順:**
1. リポジトリをクローン
2. VS Code/Cursorでフォルダを開く
3. 「**Reopen in Container**」を選択
4. 初回ビルド完了後、上記と同じ環境確認コマンドを実行

### 🥉 **方法3: ローカル直接実行**

```bash
# Docker イメージをビルド
docker build -t nri-training-env .

# コンテナを起動
docker run -it --rm -v "$(pwd)":/workspace nri-training-env bash
```

---

## 📚 演習問題作成の基本フロー

### 1. ブランチ作成

新しい演習問題を作成する際は、**機能ブランチ**を切って作業します：

```bash
# 例: シンプルチャットの演習問題を作成する場合
git checkout -b feat/issue-123-simple-chat-exercise

# 例: RAGシステムの演習問題を作成する場合
git checkout -b feat/issue-124-rag-system-exercise
```

**命名規則**: `feat/<issue-id>-<topic>` （Conventional Commit風prefix推奨）

### 2. 必要ライブラリの追加

演習で使用するライブラリは `rye add` で追加します（**pip は使用しない**）：

```bash
# 例: LangGraph とLangChain-OpenAI の追加
rye add "langgraph>=0.3.34" "langchain-openai>=0.3.14"

# 依存関係の同期（必須）
rye sync

# 開発用ライブラリの追加例
rye add --dev pytest-mock
```

### 3. 演習問題の作成と配置

演習問題は `src/exercises/` 配下に作成してください。既存の演習問題を参考に、適切なフォルダ構成で整理してください。

### 4. 動作確認（必須）

演習問題作成後は、以下の環境で動作確認を行ってください：

```bash
# 1. Lint チェック
rye run lint

# 2. フォーマット確認
rye run format

# 3. 実際のコード実行
python src/exercises/langgraph/challenge_1_basic/work_1_simple_chat/simple_chat_challenge.py

# 4. 解答例の実行
python src/exercises/langgraph/answer_1_basic/work_1_simple_chat/simple_chat_answer.py
```

**🚨 重要**: ローカル環境で演習問題を作成した場合も、**必ずCodespacesでも動作確認**してください。受講者の多くがCodespacesを使用するため、環境差異によるトラブルを未然に防ぐことができます。

---

## 🔧 開発ツール・コマンド

| 目的         | コマンド               | 実際の処理内容                      |
| ---------- | ------------------ | ---------------------------- |
| 静的解析       | `rye run lint`     | `ruff check src tests`       |
| コード整形      | `rye run format`   | `ruff format src tests`      |
| テスト実行      | `rye run test`     | `pytest`                     |
| Lintの修正・整形 | `rye run lint-fix` | `ruff --fix`および`ruff format` |

**自動フォーマット**: ファイル保存時（⌘ + S）に自動でRuffフォーマット + Import整理が実行されます。

---

## 📋 演習問題作成チェックリスト

### 作成前
- [ ] Issue番号を確認し、適切なブランチ名で作業開始
- [ ] 必要なライブラリを `rye add` で追加・同期済み

### 作成中
- [ ] 受講者向け雛形（`*_challenge.py`）を作成
- [ ] 解答例（`*_answer.py`）を作成
- [ ] 問題説明（`*.md`）を作成
- [ ] 図解やフローチャート（`.png`）があれば追加

### 作成後（必須）
- [ ] `rye run lint` でLintエラーなし
- [ ] ローカル環境で演習・解答ともに実行確認済み
- [ ] **Codespacesでも動作確認済み** ⭐
- [ ] commit & push → Pull Request作成

---

## 🐳 CI/CD パイプライン

### 現状のCI設定

このリポジトリでは以下のCIが自動実行されます：

| Workflow | 実行タイミング | 処理内容 |
| --- | --- | --- |
| **Lint & Test** | Push・PR作成時 | ・Ruff によるコード静的解析<br>・コード整形チェック<br>・Pytest によるテスト実行 |
| **Docker Build** | Push・PR作成時 | ・Dockerfile の静的解析（Hadolint）<br>・Dockerイメージのビルド確認<br>・基本動作テスト |

### 各PRでチェックされる項目

Pull Request作成時は、以下の条件を満たす必要があります：

- ✅ **Lint & Test**: コード品質・テストが全て通過
- ✅ **Docker Build**: 環境構築が正常に完了
- ✅ **レビュー承認**: 1名以上からの承認

**※すべてのCIが緑色（成功）になってからマージ可能です**

---

## 🆘 よくある問題と解決法

| 症状                      | 対処方法                                                              |
| ----------------------- | ----------------------------------------------------------------- |
| コンテナビルドが失敗する            | DockerまたはOrbStackが起動していることを確認し、**Rebuild Without Cache**を試してください。 |
| Codespacesでビルドが失敗する      | 「Create codespace with options」から「**2-core**」以上のマシンタイプを選択してリトライ。 |
| ライブラリ追加後にImportErrorが発生 | `rye sync`を再実行してください。                                             |
| 依存関係の競合が起きた場合           | `rye lock --update && rye sync`を実行してください。                         |
| pre-commitが動かない         | `rye run pre-commit install --overwrite`を実行してください。                |
| 演習コードが動かない             | **Codespacesで同じコードを実行**して環境差異がないか確認してください。                      |

