from rest_framework import serializers
from .models import Room, Booking


class RoomSerializer(serializers.ModelSerializer):
    owner_name = serializers.SerializerMethodField()

    class Meta:
        model = Room
        fields = [
            "id",
            "owner",
            "owner_name",
            "name",
            "description",
            "image",
            "capacity",
            "price_per_hour",
            "is_active",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "owner",
            "owner_name",
            "is_active",
            "created_at",
        ]

    def get_owner_name(self, obj):
        return f"{obj.owner.first_name} {obj.owner.last_name}".strip() or obj.owner.email


class BookingSerializer(serializers.ModelSerializer):
    room_name = serializers.CharField(
        source="room.name",
        read_only=True
    )

    class Meta:
        model = Booking
        fields = [
            "id",
            "room",
            "room_name",
            "date",
            "start_time",
            "end_time",
            "is_cancelled",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "room_name",
            "is_cancelled",
            "created_at",
        ]
