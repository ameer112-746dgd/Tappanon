# backend/account/serializers.py
from rest_framework import serializers
from users.models import CustomUser

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        # Add 'work_for' to the list of fields
        fields = ('username', 'email', 'first_name', 'last_name', 'work_for')
        read_only_fields = ('username',)