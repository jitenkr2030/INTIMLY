from rest_framework import serializers
from .models import Match, Conversation, Message
class MatchSerializer(serializers.ModelSerializer):
    class Meta: model=Match; fields=("id","user_a","user_b","created_at","is_active")
class MessageSerializer(serializers.ModelSerializer):
    class Meta: model=Message; fields=("id","sender","body","created_at","is_deleted")
        # Sender and conversation are assigned by the server.
