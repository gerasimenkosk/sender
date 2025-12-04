from django.core.validators import RegexValidator
from django.db import models

phone_validator = RegexValidator(
    regex=r"^\d{11}$",
)
name_validator = RegexValidator(
    regex=r"^[a-zA-Zа-яёА-ЯЁ\s\-]*$",
)

telegram_validator = RegexValidator(
    regex=r"^\d{6,12}$",
)


class PhoneField(models.CharField):
    description = "phone"
    default_validators = [phone_validator]

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("max_length", 11)
        super().__init__(*args, **kwargs)


class TelegramField(models.CharField):
    description = "telegram_id"
    default_validators = [telegram_validator]

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("max_length", 12)
        super().__init__(*args, **kwargs)
