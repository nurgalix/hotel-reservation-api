from django.contrib import admin

from bookings.models import Room, Booking


# Register your models here.
@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("number", "price_per_night", "capacity")
    search_fields = ("number",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("user", "room", "check_in", "check_out", "created_at")
    list_filter = ("check_in", "room")
