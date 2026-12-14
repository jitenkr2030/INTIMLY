from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer, UserSerializer
class RegisterView(generics.CreateAPIView):
    serializer_class=RegisterSerializer
    permission_classes=[permissions.AllowAny]
    def create(self,request,*args,**kwargs):
        s=self.get_serializer(data=request.data); s.is_valid(raise_exception=True); user=s.save()
        # Development convenience: account is created, but age assurance remains pending.
        return Response({"user":UserSerializer(user).data,"message":"Account created. Complete approved age assurance before full discovery access."},status=201)
class MeView(APIView):
    def get(self,request): return Response(UserSerializer(request.user).data)
