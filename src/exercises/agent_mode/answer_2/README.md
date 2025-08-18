# 社内メール配信システム - バグ修正の解答と解説

## バグの概要
社内メール配信システムでは、以下の2つのバグが発生していました。
* 複数部署に所属している社員に対して、同じメールが重複して送信される
* 休職中の社員に対して、メールが送信される

### 問題が発生したテストケース
特に`Example6`（全部署向けに社内メールを配信）のケースで以下の不具合が発生していました：
* 期待される送信メンバー一覧は19名
* 実際に送信されるメンバー一覧は21名
* 差分: 山本健太さん（id="010"）と中村花子さん（id="018"）が重複している

## バグの原因
バグの原因は「重複削除のロジックミス」です。  
なぜ、期待されるはずの19名宛てのメール配信に対して、21名（うち2名は重複している）宛てにメールが配信されてしまったのかを以下で解説します。

### 問題のコード
#### 問題のコード1（recipient_resolver.pyの67行目）
```
async def exclude_email_list(
    self, exclude_users: list[MemberDetail], emails: list[str]
) -> list[str]:
    """ユーザーID一覧からメールアドレスを除外する."""
    for member in exclude_users:
        exclude_email: str = member.email

        try:
            exclude_idx: int = emails.index(exclude_email)
            emails.pop(exclude_idx)
        except ValueError:
            # 除外するメールアドレスが送信予定のメールアドレスにない場合は
            continue

    return emails
```
この実装は、一見すると適切にメールアドレスを除外することができています。  
しかし、以下の場面においては、適切に動作しないことが考えられます。
* 引数`emails`にて渡されたデータに、同一のメールアドレスが2つ以上含まれており、かつそのメールアドレスが除外対象でない場合
* 引数`emails`にて渡されたデータに、同一のメールアドレスが3つ以上含まれており、かつ除外対象に1つメールアドレスが含まれている場合
整理すると、上述の場面はすなわち、引数`emails`にn個（n>=1）の同一のメールアドレスが含まれている、かつ除外対象にそのメールアドレスがn-2個未満含まれている場合です。
    * ex1: 引数`emails`に2個、除外対象に0個
    * ex2: 引数`emails`に5個、除外対象に3個

ここで注目するべきは、問題のコード1で取り上げた「除外する処理」にあります。  
try-exceptのうち、tryにて除外する処理が**1度のみ**実施されます（=pop()）。  
1度のみメールアドレスの除外処理が実施されるため、3つ以上の部署に所属する社員に対して除外処理を1度のみ実施した場合に、重複してメールが配信されてしまいました。

`Example6`のテストケースにおいては、中村花子さん（id="018"）が3つの部署に所属していながら、1つの部署のみ休職するという複雑な状況下だったため、中村花子さん宛てに2つの重複したメールが配信されてしまいました。

---

#### 問題のコード2（recipient_resolver.pyの41行目）
```
async def fetch_email_list(
    self,
    department_names: list[
        Literal["accounting", "development", "design", "marketing", "sales", "hr"]
    ],
) -> list[str]:
    """部署名からメールアドレス一覧を取得する."""
    target_members: list[
        MemberDetail
    ] = await self.department.fetch_member_list_by_departments(department_names)
    emails: list[str] = [member.email for member in target_members]

    return emails
```
この実装は、指定した部署名に所属する社員の個人情報を取得して、その個人情報の中からメールアドレスのみを取得する処理です。  
この処理のままでは、**複数部署に所属する社員の個人情報を重複して取得**してしまいます。例えば、部署Aと部署Bに所属する社員がいる場合、この2つの部署名を指定することで、同一のメールアドレスが重複して取得されてしまいます。

`Example6`のテストケースにおいては、山本健太さん（id="010"）が2つの部署に所属していたため、重複してメールが配信されてしまいました。

## 修正方法
以下の2つの修正アプローチが考えられます：

### 1. set型を使った修正（採用解）
最終的なメールアドレス一覧をlist型で管理せず、set型で管理することで重複の除去ができます（問題コード1の修正）。  
Pythonにおけるset型は**集合型**と呼ばれており、重複を許さない、かつ順番を保持しないという特性があります（[公式ドキュメント](https://docs.python.org/ja/3.12/tutorial/datastructures.html#sets)）。
```
async def exclude_email_list(
    self, exclude_users: list[MemberDetail], emails: list[str]
) -> list[str]:
    """ユーザーID一覧からメールアドレスを除外する."""
    for member in exclude_users:
        exclude_email: str = member.email

        try:
            exclude_idx: int = emails.index(exclude_email)
            emails.pop(exclude_idx)
        except ValueError:
            # 除外するメールアドレスが送信予定のメールアドレスにない場合は
            continue
    
    emails = set(emails)  # 重要: set型によって、重複したデータを除外する

    return list(emails)  # 後でjson形式で扱いたいため、list型に戻す
```
※ただし、`exclude_email_list()`という命名の通り、この関数内では指定されたメールアドレスの除外のみが責任範囲になります（=単一責任の原則）。  
そのため、重複を除去するために別の関数（ex: `dedupulicate_email_list()`）を用意することが望ましいです。  
流れのイメージは、`メールアドレス一覧を取得 -> 一部除外 -> 重複削除`の順です。

### 2. 重複していないものを残す（非推奨）
除外対象のメールアドレスを探して除外するのではなく、除外対象のメールアドレス以外を残すことで、重複削除の効果も期待できます（問題コード1の修正）。
```
async def exclude_email_list(
    self, exclude_users: list[MemberDetail], emails: list[str]
) -> list[str]:
    """ユーザーID一覧からメールアドレスを除外する."""
    # 除外対象のメールアドレス一覧を取得する
    exclude_emails = []
    for member in exclude_users:
        exclude_email: str = member.email
        exclude_emails.append(exclude_email)
    
    # 除外対象のメールアドレスに含まれていないものに絞る
    seen = []  # 一度目を通したメールアドレスを保持
    deduplicated_emails = []  # 重複除去後のメールアドレス一覧を保持

    for email in emails:
        # 重要: 一度も目を通していない、かつ除外対象ではないに追加する
        if email not in seen:
            if email not in exclude_emails:
                deduplicated_emails.append(email)
        else:
            # 重要: 除外対象ではあるが、1度だけは残す
            if email in exclude_emails:
                if seen.count(email) == 1:
                    deduplicated_emails.append(email)
        
        seen.append(email)
    
    return deduplicated_emails
```
**※ただし、この修正方法は、今回のテストケースにおいては`Success 6 / 6.`になりますが、別のテストケースでは失敗してしまいます。例えば、除外対象リストに複数部署に所属する同一人物が2名指定された場合、失敗になります。**  
あくまで、テストケースが成功するための修正例として挙げていますが、この修正方法は不適切です。

## 改善提案
コードの一部を修正するわけではないですが、バグの発生を抑制する効果がありそうな改善策を、以下にまとめました。

### 1. その他の情報を処理直前まで保有しておく
メールアドレス一覧の取得や除外といった処理において、その他の情報も一緒に保有しておくことでバグの発生を抑制することが望めます（問題コード2の修正）。  
特に、問題コード2の処理においてメールアドレス一覧を取得していますが、この時点でメールアドレスの重複が発生しています。しかし、複数部署に所属する社員は、1つの部署だけ休職するケースが考えられるため、この時点で重複の削除をしてしまうと、そこで新たなバグが発生してしまいます。  
そこで、指定された部署名からメールアドレス一覧のみを取得せず、社員の個人情報をそのまま取得することで、メールアドレスを一意に特定することができます（社員IDや部署IDが伴っているため）。  
```
async def fetch_email_list(
    self,
    department_names: list[
        Literal["accounting", "development", "design", "marketing", "sales", "hr"]
    ],
) -> list[tuple[str, str]]:
    """部署名からメールアドレス一覧を取得する."""
    target_members: list[
        MemberDetail
    ] = await self.department.fetch_member_list_by_departments(department_names)

    # メールアドレスと部署IDを一緒に保有する
    emails: list[tuple[str, str]] = []
    for member in target_members:
        department_id: str = member.department_id
        email: str = member.email

        emails.append(tuple(department_id, email))

    return emails
```
※tuple型で保有すると部署IDとメールアドレスの順番がわかりにくいため、辞書型で保有したり、dataclassでデータ型を保有することが望ましいです。

### 2. データ構造を見直す
`config/groups.json`を見てみると、社員の個人情報が並んでいますが、このデータをそのまま扱うのではなく、主キーとなる情報を抽出するだけでも、バグの抑制が期待できます。  
`config/groups.json`を直接触るのではなく、Pythonで扱いやすい形にするだけです。そうすることで、部署名から社員を抽出するロジックの実装の仕方が変わるかと思います。部署名から社員情報を抽出するときに重複が生じていましたが、社員情報から部署名を探せるようなデータ構造にすることでも、ある程度はバグの抑制に繋がると考えられます。

## 修正による効果
修正後は全てのテストケース（`Example1`〜`Example6`）が正常に通過します：
```
Example 1.
[
  {
    "to": "ichiro_suzuki@example.co.jp",
    "subject": "Test Case: 1",
    "body": "This is a test email."
  },
  {
    ...
  }
]
OK!

Example 2.
[...]
OK!

Example 3.
[...]
OK!

Example 4.
[...]
OK!

Example 5.
[...]
OK!

Example 6.
[...]
OK!

Success: 6 / 6.
```
