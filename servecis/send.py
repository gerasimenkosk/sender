from typing import Any, Dict

from django.core.mail import send_mail
import requests


from sender import settings


class SenderBase:
    def send(self, to: str, subject: str | None, message: str) -> Any:
        raise NotImplementedError()


class EmailSender(SenderBase):
    def send(self, to: str, subject: str, message: str) -> None:
        send_mail(subject, message, "info@mail.ru", [to])


class TelegramSender(SenderBase):
    TOKEN = settings.TG_TOKEN

    def send(self, to: str, subject: str | None, message: str) -> None:
        url = f"{settings.TG_BASE_URL}{self.TOKEN}/sendMessage"
        requests.post(url, data={"chat_id": to, "text": message})


class SMSAeroSender(SenderBase):
    BASE_URL = settings.SMSAERO_BASE_URL

    def send(self, to: str, subject: str | None, message: str) -> Dict[str, Any]:
        payload = {
            "number": to,
            "sign": settings.SMSAERO_SIGN,
            "text": message
        }

        auth = (settings.SMSAERO_EMAIL, settings.SMSAERO_API_KEY)

        response = requests.post(self.BASE_URL, json=payload, auth=auth)
        data = response.json()

        return data
