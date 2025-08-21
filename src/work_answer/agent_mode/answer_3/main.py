import asyncio
import inspect
import json
import os
from typing import Literal

from mail_sender import Mail
from recipient_resolver import Address
from user_directory import MemberDetail, User

ANSWER_FILE_PATH: str = os.path.join(
    "src", "exercises", "agent_mode", "answer_2", "config", "answer.json"
)


class Answer:
    """想定解を取得するクラス."""

    def fetch_answer(self) -> dict:
        """想定解を取得する."""
        with open(ANSWER_FILE_PATH, "r", encoding="utf-8") as rf:
            data: dict = json.load(rf)

        return data


class Message:
    """メッセージクラス."""

    async def add_color(self, message: str, color: Literal["red", "green"]) -> str:
        """メッセージに色をつける.

        Parameters
        ----------
        message: str
            メッセージ.
        color: Literal["red", "green"]
            色の指定（"red" または "green"）.

        Returns
        -------
        message: str
            色をつけたメッセージ.

        """
        match color:
            case "red":
                message = f"\033[31m{message}\033[0m"
            case "green":
                message = f"\033[32m{message}\033[0m"

        return message

    async def output_message(
        self, template_emails_json: str, true_result_json: str, example_name: str
    ) -> bool:
        """計算結果を出力する.

        Parameters
        ----------
        template_emails_json: str
            メールテンプレートのリスト（json形式）.
        true_result_json: str
            正しい結果（json形式）.
        example_name: str
            実行例の名前（ex: Example 1）.

        Returns
        -------
        result: bool
            成功した場合はTrue, 失敗した場合はFalse.

        """
        try:  # 成功
            assert sorted(template_emails_json) == sorted(true_result_json)
            ok_message = await self.add_color("OK!", color="green")
            message = f"{example_name}.\n```\n{template_emails_json}\n```\n{ok_message}"
            print(message, end="\n\n")

            return True
        except AssertionError:  # 失敗
            bad_message = await self.add_color(
                f"But got,\n```\n{template_emails_json}\n```", color="red"
            )
            message = f"{example_name}. Actually,\n```\n{true_result_json}\n```\n{bad_message}"
            print(message, end="\n\n")

            return False


class Example:
    """実行例クラス."""

    def __init__(self) -> None:
        """コンストラクタ."""
        self.address = Address()
        self.mail = Mail()
        self.message_option = Message()

        # 除外するユーザーのリスト
        _user = User()
        self.exclude_members: list[MemberDetail] = _user.fetch_exclusion_list()

        # 想定解を用意する
        _answer = Answer()
        self.answers = _answer.fetch_answer()

        # 成功した実行例のカウント
        self.success_cnt = 0

    async def _execute_example(
        self,
        department_names: list[
            Literal["accounting", "development", "design", "marketing", "sales", "hr"]
        ],
        example_num: int,
    ) -> None:
        """実行例を実行する.

        Parameters
        ----------
        department_names : list[Literal["accounting", "development", "design", "marketing", "sales", "hr"]]
            部署名のリスト
        example_num : int
            実行例の番号

        """
        # 送信対象のメールアドレスを取得する
        emails = await self.address.fetch_email_list(department_names=department_names)
        emails = await self.address.exclude_email_list(self.exclude_members, emails)

        # メールをjson形式で送信する（今回は標準出力するだけ）
        template_emails = await self.mail.send(
            to=emails, subject=f"Test Case: {example_num}", body="This is a test email."
        )
        template_emails_json: str = json.dumps(
            template_emails, ensure_ascii=False, indent=2
        )

        # 想定解を取得する
        true_result: list[dict] = self.answers[f"answer_{example_num}"]
        true_result_json: str = json.dumps(true_result, ensure_ascii=False, indent=2)

        result: bool = await self.message_option.output_message(
            template_emails_json,
            true_result_json,
            example_name=f"Example {example_num}",
        )
        self.success_cnt += result

    async def example_1(self) -> None:
        """実行例1."""
        await self._execute_example(department_names=["accounting"], example_num=1)

    async def example_2(self) -> None:
        """実行例2."""
        await self._execute_example(department_names=["development"], example_num=2)

    async def example_3(self) -> None:
        """実行例3."""
        await self._execute_example(
            department_names=["development", "hr"], example_num=3
        )

    async def example_4(self) -> None:
        """実行例4."""
        await self._execute_example(
            department_names=["marketing", "sales"], example_num=4
        )

    async def example_5(self) -> None:
        """実行例5."""
        await self._execute_example(
            department_names=["accounting", "marketing", "sales"], example_num=5
        )

    async def example_6(self) -> None:
        """実行例6."""
        await self._execute_example(
            department_names=[
                "accounting",
                "development",
                "design",
                "marketing",
                "sales",
                "hr",
            ],
            example_num=6,
        )


async def main() -> None:
    """メイン."""
    examples = Example()
    message = Message()

    # 実行例の総数を取得する
    total = (
        len(inspect.getmembers(Example, predicate=inspect.isfunction)) - 2
    )  # __init__()と_execute_example()を除くため-2する

    # 用意した例を実行する
    for method_tuple in inspect.getmembers(Example, predicate=inspect.isfunction):
        method_name: str = method_tuple[0]
        if method_name in ["__init__", "_execute_example"]:
            continue

        method = getattr(examples, method_name)
        await method()

    success_cnt: int = examples.success_cnt
    if success_cnt == total:
        result_message: str = await message.add_color(
            f"{success_cnt} / {total}", color="green"
        )
    else:
        result_message: str = await message.add_color(
            f"{success_cnt} / {total}", color="red"
        )

    print(f"Success: {result_message}.")


if __name__ == "__main__":
    asyncio.run(main())
