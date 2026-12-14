from django.conf import settings
from django.db import models
class UserProfile(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="profile")
    display_name=models.CharField(max_length=60)
    bio=models.CharField(max_length=500,blank=True)
    city=models.CharField(max_length=100,blank=True)
    country=models.CharField(max_length=100,default="India")
    languages=models.JSONField(default=list,blank=True)
    interests=models.JSONField(default=list,blank=True)
    gender_identity=models.CharField(max_length=80,blank=True)
    pronouns=models.CharField(max_length=40,blank=True)
    orientation=models.CharField(max_length=80,blank=True)
    is_visible=models.BooleanField(default=True)
    is_paused=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self): return self.display_name
class FWBPreference(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="fwb_preferences")
    # The only relationship category is intentionally fixed and not user-selectable.
    relationship_category=models.CharField(max_length=30,default="friends_with_benefits",editable=False)
    min_age=models.PositiveSmallIntegerField(default=18)
    max_age=models.PositiveSmallIntegerField(default=99)
    preferred_genders=models.JSONField(default=list,blank=True)
    preferred_cities=models.JSONField(default=list,blank=True)
    preferred_interests=models.JSONField(default=list,blank=True)
    communication_style=models.CharField(max_length=100,blank=True)
    exclusivity_expectation=models.CharField(max_length=100,blank=True)
    boundaries=models.JSONField(default=list,blank=True)
    distance_km=models.PositiveSmallIntegerField(default=25)
    def clean(self):
        from django.core.exceptions import ValidationError
        if self.min_age<18: raise ValidationError("Minimum preferred age must be 18 or older.")
        if self.max_age<self.min_age: raise ValidationError("Maximum age must be >= minimum age.")
