
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Room
from .serializers import RoomSerializer


class RoomViewSet(viewsets.ModelViewSet):
    serializer_class = RoomSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Room.objects.filter(is_active=True)
        return queryset

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def perform_update(self, serializer):
        serializer.save()

    def get_permissions(self):
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsAuthenticatedOrReadOnly()]
        return super().get_permissions()

    def update(self, request, *args, **kwargs):
        room = self.get_object()

        if room.owner != request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Ви можете редагувати лише власні приміщення.")

        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        room = self.get_object()

        if room.owner != request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Ви можете видаляти лише власні приміщення.")

        return super().destroy(request, *args, **kwargs)
