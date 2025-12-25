import pytest
from bookings.models import Room, Booking
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from datetime import date


# Эта метка говорит, что тесту нужен доступ к БД
@pytest.mark.django_db
def test_prevent_double_booking():
    """
    Тест проверяет, что нельзя забронировать комнату, если она уже занята.
    """
    # 1. Подготовка: создаем клиента, юзера и комнату
    client = APIClient()
    user = User.objects.create_user(username='tester', password='password')
    room = Room.objects.create(number='101', price_per_night=100, capacity=2)

    # Логинимся (получаем токен не нужно, используем force_authenticate для теста)
    client.force_authenticate(user=user)

    # 2. Создаем ПЕРВУЮ бронь (10-15 января) - она должна пройти успешно
    Booking.objects.create(
        user=user,
        room=room,
        check_in=date(2025, 1, 10),
        check_out=date(2025, 1, 15)
    )

    # 3. Пытаемся создать ВТОРУЮ бронь на те же даты через API
    payload = {
        "room": room.id,
        "check_in": "2025-01-10",
        "check_out": "2025-01-15"
    }

    response = client.post('/api/bookings/', payload)

    # 4. Проверка: Должна быть ошибка 400 (Bad Request)
    assert response.status_code == 400
    # Проверяем текст ошибки (зависит от того, что мы писали в serializers.py)
    assert "занята" in str(response.data)