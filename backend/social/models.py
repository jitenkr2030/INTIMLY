from django.conf import settings
from django.db import models
from django.db.models import Q
class UserLike(models.Model):
    actor=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="likes_sent")
    target=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="likes_received")
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=("actor","target"),name="unique_user_like")]
class UserPass(models.Model):
    actor=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="passes_sent")
    target=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="passes_received")
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=("actor","target"),name="unique_user_pass")]
class Match(models.Model):
    user_a=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="matches_a")
    user_b=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="matches_b")
    created_at=models.DateTimeField(auto_now_add=True)
    is_active=models.BooleanField(default=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=("user_a","user_b"),name="unique_ordered_match")]
class Conversation(models.Model):
    match=models.OneToOneField(Match,on_delete=models.CASCADE,related_name="conversation")
    created_at=models.DateTimeField(auto_now_add=True)
class Message(models.Model):
    conversation=models.ForeignKey(Conversation,on_delete=models.CASCADE,related_name="messages")
    sender=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    body=models.TextField(max_length=5000)
    created_at=models.DateTimeField(auto_now_add=True)
    is_deleted=models.BooleanField(default=False)
