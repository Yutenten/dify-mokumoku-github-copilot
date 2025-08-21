import json


class Mail:
    """メールクラス."""

    async def _adjust_email(self, to: str, subject: str, body: str) -> str:
        """メール送信時に必要な調整を行う.

        Parameters
        ----------
        to : str
            送信先のメールアドレス
        subject : str
            メールの件名
        body : str
            メールの本文

        Returns
        -------
        template : str
            調整後のメールテンプレート

        """
        # json形式へ調整する
        template = json.dumps(
            {"to": to, "subject": subject, "body": body}, ensure_ascii=False, indent=4
        )

        return template

    async def send(self, to: list[str], subject: str, body: str) -> list[str]:
        """複数人にメールを送信する.

        Parameters
        ----------
        to : list[str]
            送信先のメールアドレスのリスト
        subject : str
            メールの件名
        body : str
            メールの本文

        Returns
        -------
        templates : list[str]
            調整後のメールテンプレートのリスト

        """
        templates: list[str] = []
        for email in to:
            template = await self._adjust_email(email, subject, body)
            templates.append(json.loads(template))

        return templates
