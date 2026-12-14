from django.db.models import Q
from django.contrib.auth import get_user_model
from rest_framework import viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from profiles.models import UserProfile, FWBPreference
from safety.models import UserBlock
from .models import UserLike, UserPass, Match, Conversation, Message
from .serializers import MatchSerializer, MessageSerializer
User=get_user_model()
def blocked_pair(a,b):
    return UserBlock.objects.filter(Q(blocker=a,blocked=b)|Q(blocker=b,blocked=a)).exists()
class DiscoveryView(APIView):
    def get(self,request):
        if request.user.age_assurance_status!="verified" or request.user.is_suspended:
            return Response({"detail":"Complete age assurance and ensure your account is in good standing."},status=403)
        profiles=UserProfile.objects.filter(is_visible=True,is_paused=False).exclude(user=request.user).exclude(user__is_suspended=True)
        prefs,_=FWBPreference.objects.get_or_create(user=request.user)
        profiles=profiles.filter(user__date_of_birth__isnull=False)
        profiles=profiles.exclude(user__date_of_birth__gt=None)
        profiles=profiles[:50]
        results=[]
        for p in profiles:
            if blocked_pair(request.user,p.user): continue
            age=(__import__("datetime").date.today()-p.user.date_of_birth).days//365
            if age<prefs.min_age or age>prefs.max_age: continue
            results.append({"id":str(p.user_id),"display_name":p.display_name,"bio":p.bio,"city":p.city,"interests":p.interests,"age":age})
        return Response({"results":results,"relationship_category":"friends_with_benefits"})
class LikeView(APIView):
    def post(self,request):
        target_id=request.data.get("target_id")
        try: target=User.objects.get(pk=target_id)
        except User.DoesNotExist: return Response({"detail":"Profile not found."},status=404)
        if target==request.user or target.is_suspended or request.user.is_suspended: return Response({"detail":"Not eligible."},status=400)
        if request.user.age_assurance_status!="verified" or target.age_assurance_status!="verified": return Response({"detail":"Both accounts must pass age assurance."},status=403)
        if blocked_pair(request.user,target): return Response({"detail":"Unavailable."},status=403)
        UserLike.objects.get_or_create(actor=request.user,target=target)
        reciprocal=UserLike.objects.filter(actor=target,target=request.user).exists()
        if reciprocal:
            a,b=sorted([request.user,target],key=lambda u:str(u.pk))
            match,_=Match.objects.get_or_create(user_a=a,user_b=b)
            Conversation.objects.get_or_create(match=match)
            return Response({"matched":True,"match_id":match.id},status=201)
        return Response({"matched":False,"message":"Like recorded."},status=201)
class PassView(APIView):
    def post(self,request):
        target_id=request.data.get("target_id")
        if str(request.user.pk)==str(target_id): return Response({"detail":"Invalid target."},status=400)
        target=User.objects.filter(pk=target_id).first()
        if not target: return Response({"detail":"Profile not found."},status=404)
        UserPass.objects.get_or_create(actor=request.user,target=target)
        return Response({"passed":True})
class MatchViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class=MatchSerializer
    def get_queryset(self):
        u=self.request.user
        return Match.objects.filter(Q(user_a=u)|Q(user_b=u),is_active=True)
class ConversationViewSet(viewsets.ReadOnlyModelViewSet):
    def get_queryset(self):
        u=self.request.user
        return Conversation.objects.filter(Q(match__user_a=u)|Q(match__user_b=u),match__is_active=True)
    def retrieve(self,request,pk=None):
        conv=self.get_queryset().filter(pk=pk).first()
        if not conv: return Response({"detail":"Not found."},status=404)
        return Response({"id":conv.id,"messages":MessageSerializer(conv.messages.filter(is_deleted=False),many=True).data})
    def create(self,request): return Response({"detail":"Conversations are created only by mutual matching."},status=405)
