import json
from channels.generic.websocket import AsyncJsonWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Conversation, Message
class ChatConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.user=self.scope.get("user")
        self.conversation_id=self.scope["url_route"]["kwargs"]["conversation_id"]
        if not self.user or self.user.is_anonymous or not await self.is_member():
            await self.close(code=4403); return
        self.group_name=f"conversation_{self.conversation_id}"
        await self.channel_layer.group_add(self.group_name,self.channel_name)
        await self.accept()
    @database_sync_to_async
    def is_member(self):
        return Conversation.objects.filter(pk=self.conversation_id).filter(
            __import__("django.db.models",fromlist=["Q"]).Q(match__user_a=self.user)|
            __import__("django.db.models",fromlist=["Q"]).Q(match__user_b=self.user),match__is_active=True).exists()
    async def receive_json(self,content):
        body=(content.get("body") or "").strip()
        if not body or len(body)>5000: return
        message=await self.save_message(body)
        await self.channel_layer.group_send(self.group_name,{"type":"chat.message","payload":message})
    @database_sync_to_async
    def save_message(self,body):
        conv=Conversation.objects.get(pk=self.conversation_id)
        if conv.match.user_a_id!=self.user.id and conv.match.user_b_id!=self.user.id: return {}
        if conv.match.user_a.is_suspended or conv.match.user_b.is_suspended: return {}
        msg=Message.objects.create(conversation=conv,sender=self.user,body=body)
        return {"id":msg.id,"sender_id":str(self.user.id),"body":msg.body,"created_at":msg.created_at.isoformat()}
    async def chat_message(self,event): await self.send_json(event["payload"])
    async def disconnect(self,code):
        if hasattr(self,"group_name"): await self.channel_layer.group_discard(self.group_name,self.channel_name)
