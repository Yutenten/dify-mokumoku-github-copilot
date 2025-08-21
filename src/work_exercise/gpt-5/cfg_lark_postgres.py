# 最小限: .env があれば読み込み（無ければ環境変数直読み）
try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass

from openai import OpenAI

# lark構文でPostgreSQLのクエリを生成するためのgrammar を定義
postgres_grammar = r"""
?start: query
query: "SELECT"i columns "FROM"i NAME where_clause? order_clause? limit_clause?
columns: "*" | NAME ("," NAME)*
where_clause: "WHERE"i /[^;]+/
order_clause: "ORDER"i "BY"i NAME ("DESC"i|"ASC"i)?
limit_clause: "LIMIT"i INT
NAME: /[a-zA-Z_][a-zA-Z0-9_]*/
INT: /[0-9]+/
%import common.WS
%ignore WS
"""

# プロンプト
sql_prompt_pg = (
    "postgres_grammar を呼び出して、PostgreSQL 用のクエリを生成する"
    "顧客ごとに最新の注文5件を取得する"
    "表示項目は customer_id、order_id、order_date、total_amount とし、total_amount > 500 かつ order_date > '2025-01-01' の条件で絞り込む"
)

client = OpenAI()

response_pg = client.responses.create(
    model="gpt-5",
    input=sql_prompt_pg,  # この入力は、ツールを呼び出すためのプロンプト
    text={"format": {"type": "text"}},
    tools=[
        {
            "type": "custom",  # カスタムツールを定義
            "name": "postgres_grammar",
            "description": "Executes read-only PostgreSQL queries limited to SELECT statements with LIMIT and basic WHERE/ORDER BY. YOU MUST REASON HEAVILY ABOUT THE QUERY AND MAKE SURE IT OBEYS THE GRAMMAR.",
            "format": {
                "type": "grammar",
                "syntax": "lark",
                "definition": postgres_grammar,
            },
        },
    ],
    parallel_tool_calls=False,
)

print(
    "--- モデルが生成した SQL 文字列（ツールに渡すinput = ペイロード）*ツールの実行結果ではない. ---"
)
_txt = getattr(response_pg, "output_text", "") or ""
if not _txt:
    _out = getattr(response_pg, "output", None)
    if _out:
        for _item in _out:
            _val = (
                getattr(_item, "input", None)
                or getattr(_item, "arguments", None)
                or getattr(_item, "content", None)
            )
            if _val:
                _txt = str(_val)
                break
print(_txt)
