from django.contrib import admin
from .models import Room, Booking


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "capacity",
        "price_per_hour",
        "is_active",
    )

    list_filter = ("is_active",)
    search_fields = ("name", "description")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "room",
        "user",
        "date",
        "start_time",
        "end_time",
        "is_cancelled",
    )

    list_filter = (
        "date",
        "is_cancelled",
        "room",
    )

    search_fields = (
        "room__name",
        "user__email",
    )

    readonly_fields = ("created_at",)
