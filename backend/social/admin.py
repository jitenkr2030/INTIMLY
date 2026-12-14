from django.contrib import admin
from .models import UserLike, UserPass, Match, Conversation, Message
admin.site.register([UserLike,UserPass,Match,Conversation,Message])
