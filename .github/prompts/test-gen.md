---
mode: 'agent'
tools: ['codebase', 'editFiles', 'githubRepo', 'problems', 'runTasks', 'runTests', 'testFailure', 'usages']
description: 'プロジェクト規約に準拠したPyTestテストコード作成'
---
${file} ファイルに対して、プロジェクトのリンター・フォーマッター設定に準拠したPyTestテストコードを別ファイルで作成してください。

要件：
- テスト対象ファイル: ${selection}
- プロジェクト: ${workspaceFolderBasename}
- テスト対象関数/クラス: ${input:name:テスト対象の関数またはクラス名を入力}

**テストコード規約：**
- 型ヒント（Type Hints）を必須で使用
- 行長は88文字以内
- ダブルクォートを使用
- テスト関数名は`test_機能名`の形式
- docstringに期待される動作を明記
- 各テストは一つの機能・条件のみを検証
- Arrange-Act-Assert パターンに準拠
- パラメータ化テスト（@pytest.mark.parametrize）を適切に活用
- モックが必要な場合は pytest-mock を使用

**リンター規則：**
- Ruff・Blackのフォーマット規則に準拠
- PyTest スタイルチェック（PT）に準拠
- 適切な型アノテーション（ANN）