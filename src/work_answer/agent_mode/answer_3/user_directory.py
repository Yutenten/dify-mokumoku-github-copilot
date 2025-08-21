import json
import os
from dataclasses import dataclass
from typing import Literal

# 設定ファイルのパス
CONFIG_FILE_PATH: str = os.path.join(
    "src", "exercises", "agent_mode", "answer_2", "config"
)
MEMBER_LIST_PATH: str = os.path.join(CONFIG_FILE_PATH, "groups.json")
EXCLUDE_MEMBER_LIST_PATH: str = os.path.join(CONFIG_FILE_PATH, "exclusion_list.json")


@dataclass
class MemberDetail:
    """ユーザー情報.

    Attributes
    ----------
    id (str):               ID
    department_id (str):    所属部署ID
    name (str):             名前
    role (str):             役職
    email (str):            eメールアドレス

    """

    id: str
    department_id: str
    name: str
    role: str
    email: str


class User:
    """ユーザー情報.."""

    def __init__(self) -> None:
        """コンストラクタ."""
        # jsonファイルからユーザー情報を読み込む
        with open(MEMBER_LIST_PATH, "r", encoding="utf-8") as rf:
            data: dict = json.load(rf)

        members: list[MemberDetail] = []
        for member_detail in data["members"]:
            detail_dto = MemberDetail(
                id=member_detail["id"],
                department_id=member_detail["department_id"],
                name=member_detail["name"],
                role=member_detail["role"],
                email=member_detail["email"],
            )
            members.append(detail_dto)

        self.members = members

    async def fetch_detail_from_name(self, user_name: str) -> None | MemberDetail:
        """ユーザー名から詳細情報を取得する.

        Parameters
        ----------
        user_name : str
            ユーザー名

        Returns
        -------
        member_detail: None | MemberDetail
            ユーザーの詳細情報（ユーザーが該当しない場合はNone）

        """
        for member_detail in self.members:
            if member_detail.name == user_name:
                return member_detail

    async def fetch_id_list(self) -> list[str]:
        """ユーザーID一覧を取得する.

        Returns
        -------
        member_ids: list[str]
            ユーザーID一覧

        """
        member_ids = []
        for member_detail in self.members:
            member_id: str = member_detail.id
            member_ids.append(member_id)

        return member_ids

    async def fetch_name_list(self) -> list[str]:
        """ユーザー名一覧を取得する.

        Returns
        -------
        member_names: list[str]
            ユーザー名一覧

        """
        member_names = []
        for member_detail in self.members:
            member_name: str = member_detail.name
            member_names.append(member_name)

        return member_names

    async def fetch_name_by_role(
        self, role: Literal["junior", "middle", "senior"]
    ) -> list[str]:
        """指定された役職のユーザーの名前を取得する.

        Parameters
        ----------
        role : Literal["junior", "middle", "senior"]
            役職

        Returns
        -------
        member_names: list[str]
            名前一覧

        """
        member_names = []
        for member_detail in self.members:
            if member_detail.role == role:
                member_name: str = member_detail.name
                member_names.append(member_name)

        return member_names

    def fetch_exclusion_list(self) -> list[MemberDetail]:
        """除外するユーザー一覧を取得する.

        Returns
        -------
        exclude_members: list[MemberDetail]
            除外するユーザーの詳細情報一覧

        """
        with open(EXCLUDE_MEMBER_LIST_PATH, "r", encoding="utf-8") as rf:
            data: dict = json.load(rf)

        exclude_members: list[MemberDetail] = []
        for member_detail in data["members"]:
            detail_dto = MemberDetail(
                id=member_detail["id"],
                department_id=member_detail["department_id"],
                name=member_detail["name"],
                role=member_detail["role"],
                email=member_detail["email"],
            )
            exclude_members.append(detail_dto)

        return exclude_members
