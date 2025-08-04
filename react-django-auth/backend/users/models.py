from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    id = models.AutoField(primary_key=True)  # Explicit id field
    email = models.EmailField(unique=True)
    
    # Add your new custom fields here
    work_for = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.username