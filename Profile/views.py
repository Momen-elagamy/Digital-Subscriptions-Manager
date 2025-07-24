# profile/views.py

from rest_framework import generics, permissions
from .serializers import ProfileSerializer
from django.contrib.auth import get_user_model

User = get_user_model()

class ProfileView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
