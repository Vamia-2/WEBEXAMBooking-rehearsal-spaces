from django.db import models
from django.conf import settings


class Room(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="rooms",
        verbose_name="Власник"
    )

    name = models.CharField(
        max_length=150,
        verbose_name="Назва приміщення"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Опис"
    )

    image = models.ImageField(
        upload_to="rooms/",
        blank=True,
        null=True,
        verbose_name="Фотографія"
    )

    capacity = models.PositiveIntegerField(
        default=1,
        verbose_name="Місткість"
    )

    price_per_hour = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0,
        verbose_name="Ціна за годину"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Активне"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата створення"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Приміщення"
        verbose_name_plural = "Приміщення"


class Booking(models.Model):
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Приміщення"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Користувач"
    )

    date = models.DateField(verbose_name="Дата бронювання")
    start_time = models.TimeField(verbose_name="Початок")
    end_time = models.TimeField(verbose_name="Кінець")

    is_cancelled = models.BooleanField(
        default=False,
        verbose_name="Скасовано"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Створено"
    )

    def __str__(self):
        return (
            f"{self.room.name} — {self.date} "
            f"({self.start_time}-{self.end_time})"
        )

    class Meta:
        verbose_name = "Бронювання"
        verbose_name_plural = "Бронювання"
        ordering = ["date", "start_time"]
        constraints = [
            models.UniqueConstraint(
                fields=["room", "date", "start_time"],
                condition=models.Q(is_cancelled=False),
                name="unique_active_room_booking"
            )
        ]
