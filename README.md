# NRI研修・演習問題開発環境

**NRI様向けAI Native開発研修の演習問題を作成・実行するための開発環境テンプレート**です。  
Docker と Rye をベースに構成されており、**Dev Container によって環境の違いを気にせず**演習問題の開発を始められます。
ライブラリの追加も `rye add` だけで簡単に行えます。

> **🛠 詳しい環境構築手順と演習問題作成方法は [docs/USAGE.md](docs/USAGE.md) を参照してください。**

---


## 🌐 GitHub Codespacesでの利用方法（推奨）

このテンプレートはGitHub Codespacesに最適化されています。以下の手順で簡単に利用できます：

1. リポジトリのコードタブから「Code」ボタンをクリック
2. 「Codespaces」タブを選択
3. 「Create codespace on main」をクリック

これで自動的にコンテナ環境が構築され、ブラウザ上でVS Codeと同等の開発環境が利用できます。

**※演習問題作成後は必ずCodespacesでも動作確認を行ってください。**
