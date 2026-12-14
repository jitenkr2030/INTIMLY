from django.contrib import admin
from .models import UserBlock, UserReport, ModerationCase, PrivacySetting
admin.site.register([UserBlock,UserReport,ModerationCase,PrivacySetting])
