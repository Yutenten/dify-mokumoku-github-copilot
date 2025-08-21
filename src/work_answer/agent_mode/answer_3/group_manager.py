import json
import os
from dataclasses import dataclass
from typing import Literal

from user_directory import MemberDetail, User

MEMBER_LIST_PATH: str = os.path.join(
    "src", "exercises", "agent_mode", "answer_2", "config", "groups.json"
)


@dataclass
class Department:
    """部署情報.

    Attributes
    ----------
    id (str):   部署ID
    name (str): 部署名

    """

    id: str
    name: str


@dataclass
class DepartmentId:
    """部署IDの定数."""

    accounting = "001"
    development = "002"
    design = "003"
    marketing = "004"
    sales = "005"
    hr = "006"


class Group:
    """グループに所属するユーザーを管理するクラス."""

    def __init__(self) -> None:
        """コンストラクタ."""
        # ユーザー情報を取得
        _user = User()
        self.members: list[MemberDetail] = _user.members

        # 部署情報を取得
        with open(MEMBER_LIST_PATH, "r", encoding="utf-8") as rf:
            data: dict = json.load(rf)

        departments: dict[str, Department] = {}
        for department_name, department_detail in data["department"].items():
            department_dto = Department(
                id=department_detail["id"], name=department_detail["name"]
            )
            departments[department_name] = department_dto

        self.departments = departments

    async def fetch_department_list(self) -> list[str]:
        """部署名一覧を取得する.

        Returns
        -------
        department_names: list[str]
            部署一覧

        """
        department_names = []
        for department_detail in self.departments.values():
            department_name: str = department_detail.name
            department_names.append(department_name)

        return department_names

    async def fetch_department_id_list(self) -> list[str]:
        """部署ID一覧を取得する.

        Returns
        -------
        department_ids: list[str]
            部署ID一覧

        """
        departments_ids = []
        for department_detail in self.departments.values():
            department_id: str = department_detail.id
            departments_ids.append(department_id)

        return departments_ids

    async def fetch_member_list_by_departments(
        self,
        department_names: list[
            Literal["accounting", "development", "design", "marketing", "sales", "hr"]
        ],
    ) -> list[MemberDetail]:
        """指定された部署のユーザー一覧を取得する.

        Parameters
        ----------
        department_names: list[Literal["accounting", "development", "design", "marketing", "sales", "hr"]]
            部署名のリスト（複数の部署名を指名することも可）

        """
        # 部署名を部署IDに変換する
        department_ids: list[str] = []
        for name in department_names:
            id: str = self.departments[name].id
            department_ids.append(id)

        # 部署IDと一致するユーザーを取得する
        members = []
        for member_detail in self.members:
            department_id = member_detail.department_id

            if department_id in department_ids:
                members.append(member_detail)

        return members
