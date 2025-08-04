from rest_framework import generics, permissions
from .serializers import UserProfileSerializer

class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    View to retrieve and update user profile.
    """
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        """
        Overrides the default get_object to return the current
        authenticated user's profile.
        """
        return self.request.user