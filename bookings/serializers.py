from typing import Dict, Any

from rest_framework import serializers
from .models import *


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = "__all__"


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = "__all__"
        read_only_fields = ("user", "created_at")

    def validate(self, data) -> Dict[str, Any]:
        check_in = data["check_in"]
        check_out = data["check_out"]
        room = data["room"]

        if check_in >= check_out:
            raise serializers.ValidationError(
                "Дата выезда должна быть позже даты заезда!"
            )

        overlapping_bookings = Booking.objects.filter(
            room=room, check_in__lt=check_out, check_out__gt=check_in
        )

        if overlapping_bookings.exists():
            raise serializers.ValidationError(
                "Эта комната уже занята на выбранные даты!"
            )

        return data
