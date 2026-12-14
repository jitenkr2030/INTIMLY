import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=24, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    age_assurance_status = models.CharField(max_length=20, default="pending", choices=[("pending","Pending"),("verified","Verified"),("failed","Failed")])
    identity_status = models.CharField(max_length=20, default="unverified")
    is_suspended = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    REQUIRED_FIELDS = ["email"]
    def __str__(self): return self.username
