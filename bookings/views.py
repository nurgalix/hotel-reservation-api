from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated

from bookings.models import Room, Booking
from bookings.serializers import RoomSerializer, BookingSerializer


# Create your views here.


class RoomViewSet(viewsets.ModelViewSet):
    serializer_class = RoomSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ["price_per_night", "capacity"]
    ordering_fields = ["price_per_night", "capacity"]

    def get_queryset(self):
        queryset = Room.objects.all()

        # Получаем параметры из URL (например: ?check_in=2025-01-10&check_out=2025-01-15)
        start = self.request.GET.get("check_in")
        end = self.request.GET.get("check_out")

        if start and end:
            # 1. Находим брони, которые пересекаются с нашим запросом
            # (Логика: начало брони < наш конец И конец брони > наше начало)
            busy_rooms_ids = Booking.objects.filter(
                check_in__lt=end, check_out__gt=start
            ).values_list("room_id", flat=True)

            # 2. Исключаем (exclude) эти комнаты из общего списка
            queryset = queryset.exclude(id__in=busy_rooms_ids)

        return queryset


class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Booking.objects.all()
        return Booking.objects.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
