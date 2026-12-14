from django.conf import settings
from django.db import models
class SubscriptionPlan(models.Model):
    code=models.SlugField(unique=True)
    name=models.CharField(max_length=80)
    price_inr=models.PositiveIntegerField(default=0)
    billing_period=models.CharField(max_length=20,default="monthly")
    is_active=models.BooleanField(default=True)
    entitlements=models.JSONField(default=list,blank=True)
    def __str__(self): return self.name
class Subscription(models.Model):
    STATUS=[("pending","Pending"),("active","Active"),("cancelled","Cancelled"),("expired","Expired"),("failed","Failed")]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    plan=models.ForeignKey(SubscriptionPlan,on_delete=models.PROTECT)
    status=models.CharField(max_length=20,choices=STATUS,default="pending")
    provider_reference=models.CharField(max_length=150,blank=True)
    started_at=models.DateTimeField(null=True,blank=True)
    ends_at=models.DateTimeField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
class Payment(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    subscription=models.ForeignKey(Subscription,null=True,blank=True,on_delete=models.SET_NULL)
    amount_paise=models.PositiveIntegerField()
    currency=models.CharField(max_length=3,default="INR")
    provider=models.CharField(max_length=30,default="manual")
    provider_payment_id=models.CharField(max_length=150,blank=True)
    status=models.CharField(max_length=20,default="created")
    created_at=models.DateTimeField(auto_now_add=True)
class ProfileBoost(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    starts_at=models.DateTimeField()
    ends_at=models.DateTimeField()
    status=models.CharField(max_length=20,default="pending")
