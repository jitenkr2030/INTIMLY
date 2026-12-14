from django.contrib import admin
from .models import SubscriptionPlan, Subscription, Payment, ProfileBoost
admin.site.register([SubscriptionPlan,Subscription,Payment,ProfileBoost])
