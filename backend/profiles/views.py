from rest_framework import viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import UserProfile, FWBPreference
from .serializers import ProfileSerializer, PreferenceSerializer
class ProfileViewSet(viewsets.ModelViewSet):
    serializer_class=ProfileSerializer
    permission_classes=[permissions.IsAuthenticated]
    def get_queryset(self):
        return UserProfile.objects.filter(user=self.request.user) if self.action in ("retrieve","update","partial_update","destroy") else UserProfile.objects.filter(is_visible=True,is_paused=False)
    def perform_create(self,serializer): serializer.save(user=self.request.user)
    def list(self,request):
        obj,created=UserProfile.objects.get_or_create(user=request.user,defaults={"display_name":request.user.username})
        return Response(self.get_serializer(obj).data)
    def retrieve(self,request,pk=None):
        obj=UserProfile.objects.get(user=request.user)
        return Response(self.get_serializer(obj).data)
class PreferenceView(APIView):
    def get(self,request):
        obj,_=FWBPreference.objects.get_or_create(user=request.user)
        return Response(PreferenceSerializer(obj).data)
    def put(self,request):
        obj,_=FWBPreference.objects.get_or_create(user=request.user)
        s=PreferenceSerializer(obj,data=request.data,partial=True); s.is_valid(raise_exception=True); s.save()
        return Response(s.data)
    patch=put
