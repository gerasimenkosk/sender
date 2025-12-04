from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

from apps.users.models.utils import PhoneField, TelegramField, name_validator


class User(AbstractUser):
    username = models.CharField(
        verbose_name="Логин",
        max_length=50,
        unique=True,
        validators=[AbstractUser.username_validator],
        error_messages={
            "unique": "Пользователь с таким логином уже существует.",
        },
    )

    first_name = models.CharField(
        verbose_name="Имя",
        max_length=50,
        validators=[name_validator],
    )

    last_name = models.CharField(
        verbose_name="Фамилия",
        max_length=50,
        validators=[name_validator],
    )

    middle_name = models.CharField(
        verbose_name="Отчество",
        max_length=50,
        validators=[name_validator],
        blank=True,
    )

    email = models.EmailField(
        verbose_name="Email",
        unique=True,
        max_length=80,
        blank=True,
        error_messages={
            "unique": "Пользователь с таким email уже существует.",
        },
    )

    phone = PhoneField(
        verbose_name="Телефон",
        blank=True,
    )

    is_active = models.BooleanField(
        verbose_name="Пользователь активен",
        default=True,
    )

    groups = models.ManyToManyField(
        Group,
        related_name="users",
        blank=True,
        verbose_name="Роли",
    )

    user_permissions = models.ManyToManyField(
        Permission,
        related_name="users",
        blank=True,
        verbose_name="Права",
    )

    telegram_id = TelegramField(
        verbose_name="ТГ",
        blank=True,
        unique=True,
        error_messages={"unique": "Пользователь с таким тг уже существует."},
        null=True,
    )

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    @property
    def full_name(self):
        full_name = f"{self.last_name} {self.first_name} {self.middle_name}"
        return full_name.strip()

    def __str__(self):
        return self.full_name
