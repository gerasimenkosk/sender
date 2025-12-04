from django.contrib.auth import get_user_model

from apps.users.templates.users.constants import NOTIFICATION_TEMPLATE
from sender.celery import app

from apps.users.models import User
from servecis.send import EmailSender, TelegramSender, SMSAeroSender


def render_notification_text(user, body: str):
    return NOTIFICATION_TEMPLATE.format(
        full_name=user.full_name,
        body=body,
    )

User = get_user_model()
email_sender = EmailSender()
tg_sender = TelegramSender()
sms_sender = SMSAeroSender()

@app.task(bind=True)
def send_email_notification(user_id, subject, body):
    user = User.objects.get(id=user_id)

    if not user.email:
        return send_sms_notification.delay(user_id, subject, body)

    message = render_notification_text(user, body)

    try:
        email_sender.send(user.email, subject, message)
        return True

    except Exception as e:
        return send_sms_notification.delay(user_id, subject, body)

@app.task(bind=True, max_retries=3)
def send_sms_notification(user_id, subject, body):
    user = User.objects.get(id=user_id)
    if not user.phone:
        return send_telegram_notification.delay(user_id, subject, body)

    message = render_notification_text(user, body)

    try:
        sms_sender.send(user.phone, subject, message)
        return True

    except Exception as e:
        return send_telegram_notification.delay(user_id, subject, body)

@app.task(bind=True)
def send_telegram_notification(self, user_id, subject, body):
    user = User.objects.get(id=user_id)

    if not user.telegram_id:
        raise self.retry(
            max_retries=2,
            countdown=30,
        )


    message = render_notification_text(user, body)

    try:
        tg_sender.send(subject, message, user.telegram_id)
        return True

    except Exception:
        raise self.retry(
            max_retries=2,
            countdown=30
        )

