# backend/users/serializers.py
from rest_framework import serializers
from .models import CustomUser

class UserSerializer(serializers.ModelSerializer):
    # We keep the password fields write-only for security
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, required=True, label="Confirm Password", style={'input_type': 'password'})

    class Meta:
        model = CustomUser
        # We only list the fields we want for registration
        fields = ('username', 'email', 'password', 'password2')
        extra_kwargs = {
            'email': {'required': True}
        }

    def validate(self, attrs):
        """
        Check that the two password entries match.
        """
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs

    def create(self, validated_data):
        """
        Create and return a new user instance, given the validated data.
        """
        # We no longer handle first_name, last_name, etc.
        user = CustomUser.objects.create(
            username=validated_data['username'],
            email=validated_data['email']
        )
        
        # set_password handles the hashing
        user.set_password(validated_data['password'])
        user.save()
        
        return user