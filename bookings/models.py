from django.contrib.auth.models import User
from django.db import models


# Create your models here.
class Room(models.Model):
    number = models.CharField(max_length=10, unique=True, verbose_name="Номер комнаты")
    price_per_night = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Цена за ночь"
    )
    capacity = models.PositiveIntegerField(verbose_name="Количество мест")

    def __str__(self):
        return f"Room {self.number} ({self.price_per_night})$"

    class Meta:
        verbose_name = "Комната"
        verbose_name_plural = "Комнаты"


class Booking(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Пользователь",
    )
    room = models.ForeignKey(
        Room, on_delete=models.CASCADE, related_name="bookings", verbose_name="Комната"
    )
    check_in = models.DateField(verbose_name="Дата заезда")
    check_out = models.DateField(verbose_name="Дата выезда")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"{self.user} -> {self.room} ({self.check_in} - {self.check_out})"

    class Meta:
        verbose_name = "Бронирование"
        verbose_name_plural = "Бронирования"
        ordering = ("created_at",)
