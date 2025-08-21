# NRI研修・演習問題開発環境

**NRI様向けAI Native開発研修の演習問題を作成・実行するための開発環境テンプレート**です.  
Docker と Rye をベースに構成されており、**Dev Container によって環境の違いを気にせず**演習問題の開発を始められます.
ライブラリの追加も `rye add` だけで簡単に行えます.

> **🛠 詳しい環境構築手順と演習問題作成方法は [docs/USAGE.md](docs/USAGE.md) を参照してください.**

---


## 🌐 GitHub Codespacesでの利用方法（推奨）

このテンプレートはGitHub Codespacesに最適化されています.以下の手順で簡単に利用できます：

1. リポジトリのコードタブから「Code」ボタンをクリック
2. 「Codespaces」タブを選択
3. 「Create codespace on main」をクリック

これで自動的にコンテナ環境が構築され、ブラウザ上でVS Codeと同等の開発環境が利用できます.

**※演習問題作成後は必ずCodespacesでも動作確認を行ってください.**

### 村田追記

### docstring演習問題

docstring演習問題は以下のディレクトリで実施できます：

```bash
cd src/answer/edit_mode/docstring
```

### リンターの実行方法

#### 方法1: VS Code拡張機能を使う（推奨）

VS CodeでRuff拡張機能を使うことで、リアルタイムにコードの問題を確認できます：

1. VS Codeの拡張機能パネル（Cmd+Shift+X）を開く
2. 「Ruff」を検索
3. 「Ruff - A Python linter and formatter」をインストール

**設定方法**:
1. VS Codeの設定（Cmd+,）を開く
2. 「settings.json」を編集（右上の{}アイコン）
3. 以下の設定を追加：

```json
{
    "ruff.path": ["/root/.rye/self/bin/ruff"],
    "ruff.importStrategy": "fromEnvironment",
    "ruff.interpreter": ["/root/.rye/shims/python"],
    "ruff.enable": true,
    "[python]": {
        "editor.formatOnSave": true,
        "editor.codeActionsOnSave": {
            "source.fixAll.ruff": true,
            "source.organizeImports.ruff": true
        }
    }
}
```

#### 方法2: コマンドラインで実行する

Docker経由でリンターを実行する場合は、以下のコマンドを使用してください：

```bash
# Dockerコンテナ内でリンターを実行
docker exec -w /workspace [CONTAINER_ID] /root/.rye/self/bin/ruff check src/answer/edit_mode/docstring/[ファイル名]

# 自動修正オプション付き
docker exec -w /workspace [CONTAINER_ID] /root/.rye/self/bin/ruff check --fix src/answer/edit_mode/docstring/[ファイル名]
```

※ `[CONTAINER_ID]`は `docker ps` コマンドで確認できます.

### 変更の保存

作業完了後は以下のコマンドでリポジトリに変更を保存してください：

```bash
git push origin add-exercise-demostration
```

## 📋 テスト実行方法

テストを実行するには、プロジェクトのルートディレクトリから以下のコマンドを実行してください：

```bash
# すべてのテストファイルをワイルドカードで実行
python -m pytest src/**/test_*.py
```

## 🌲 プロジェクト構成

```
nri-training/
├── Dockerfile
├── README.md
├── pyproject.toml
├── requirements.lock
├── requirements-dev.lock
├── .devcontainer/
├── .github/
│   ├── PULL_REQUEST_TEMPLATE/
│   ├── chatmodes/
│   ├── copilot-instructions.md
│   ├── prompts/
│   └── workflows/
│       ├── docker-build.yml
│       └── lint-test.yml
├── .vscode/
├── docs/
│   ├── USAGE.md
│   ├── python-style-guide.md
│   └── security_guid_sample.md
├── src/
│   ├── __init__.py
│   ├── answer/
│   │   ├── agent_mode/
│   │   ├── simple_math.py
│   │   ├── test_day5/
│   │   │   └── test_day5.ipynb
│   │   ├── test_simple_math.py
│   │   └── edit_mode/
│   │       └── docstring/
│   ├── lesson/
│   │   ├── agent_mode/
│   │   └── test_day5/
│   └── working/
│       └── __init__.py
└── tests/
    └── __init__.py
```

