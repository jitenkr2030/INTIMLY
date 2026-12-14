from django.conf import settings
from django.db import models
class UserBlock(models.Model):
    blocker=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="blocks_made")
    blocked=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="blocks_received")
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=("blocker","blocked"),name="unique_user_block")]
class UserReport(models.Model):
    STATUS=[("open","Open"),("reviewing","Reviewing"),("actioned","Actioned"),("closed","Closed")]
    reporter=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="reports_made")
    reported_user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="reports_received")
    reason=models.CharField(max_length=80)
    details=models.TextField(blank=True,max_length=3000)
    status=models.CharField(max_length=20,choices=STATUS,default="open")
    created_at=models.DateTimeField(auto_now_add=True)
class ModerationCase(models.Model):
    report=models.OneToOneField(UserReport,on_delete=models.CASCADE)
    assigned_to=models.ForeignKey(settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.SET_NULL)
    internal_notes=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
class PrivacySetting(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    incognito=models.BooleanField(default=False)
    hide_online_status=models.BooleanField(default=True)
    hide_read_receipts=models.BooleanField(default=True)
    marketing_opt_in=models.BooleanField(default=False)
