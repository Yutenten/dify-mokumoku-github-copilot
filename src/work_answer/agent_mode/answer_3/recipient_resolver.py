from typing import Literal

from group_manager import Group
from user_directory import MemberDetail, User


class Address:
    """メールの宛先を扱うクラス."""

    def __init__(self) -> None:
        """コンストラクタ."""
        self.user = User()
        self.department = Group()

        # ユーザー情報と部署情報を取得する
        self.members = self.user.members
        self.departments = self.department.departments

    async def _resolve(self, user_name: str) -> None | str:
        """メールアドレスを取得する.

        Parameters
        ----------
        user_name : str
            ユーザー名

        Returns
        -------
        email : None | str
            メールアドレス（ユーザー名が存在しない場合はNone）

        """
        member_detail: None | MemberDetail = await self.user.fetch_detail_from_name(
            user_name
        )
        if member_detail is None:
            return None

        return member_detail.email

    async def fetch_email_list(
        self,
        department_names: list[
            Literal["accounting", "development", "design", "marketing", "sales", "hr"]
        ],
    ) -> list[str]:
        """部署名からメールアドレス一覧を取得する.

        Parameters
        ----------
        department_names : list[Literal["accounting", "development", "design", "marketing", "sales", "hr"]]
            部署名のリスト

        Returns
        -------
        emails : list[str]
            メールアドレスのリスト（存在しない場合は空リスト）

        """
        target_members: list[
            MemberDetail
        ] = await self.department.fetch_member_list_by_departments(department_names)
        emails: list[str] = [member.email for member in target_members]

        return emails

    async def exclude_email_list(
        self, exclude_users: list[MemberDetail], emails: list[str]
    ) -> list[str]:
        """ユーザーID一覧からメールアドレスを除外する.

        Parameters
        ----------
        exclude_users: list[MemberDetail]
            除外するユーザーの詳細情報リスト
        emails : list[str]
            送信予定のメールアドレスのリスト

        Returns
        -------
        emails : list[str]
            指定されたユーザーを除いたメールアドレスのリスト

        """
        for member in exclude_users:
            exclude_email: str = member.email

            try:
                exclude_idx: int = emails.index(exclude_email)
                emails.pop(exclude_idx)
            except ValueError:
                # 除外するメールアドレスが送信予定のメールアドレスにない場合は
                continue

        return list(set(emails))
