from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import UserBlock, UserReport, PrivacySetting
User=get_user_model()
class BlockView(APIView):
    def get(self,request):
        return Response([{"user_id":str(x.blocked_id)} for x in UserBlock.objects.filter(blocker=request.user)])
    def post(self,request):
        target=User.objects.filter(pk=request.data.get("user_id")).first()
        if not target or target==request.user: return Response({"detail":"Invalid user."},status=400)
        UserBlock.objects.get_or_create(blocker=request.user,blocked=target)
        from social.models import Match
        from django.db.models import Q
        Match.objects.filter(Q(user_a=request.user,user_b=target)|Q(user_a=target,user_b=request.user)).update(is_active=False)
        return Response({"blocked":True},status=201)
class ReportView(APIView):
    def post(self,request):
        target=User.objects.filter(pk=request.data.get("user_id")).first()
        reason=(request.data.get("reason") or "").strip()
        if not target or target==request.user or not reason: return Response({"detail":"Valid user_id and reason required."},status=400)
        report=UserReport.objects.create(reporter=request.user,reported_user=target,reason=reason,details=request.data.get("details",""))
        from .models import ModerationCase
        ModerationCase.objects.create(report=report)
        return Response({"report_id":report.id,"status":report.status},status=201)
class PrivacyView(APIView):
    def get(self,request):
        obj,_=PrivacySetting.objects.get_or_create(user=request.user)
        return Response({"incognito":obj.incognito,"hide_online_status":obj.hide_online_status,"hide_read_receipts":obj.hide_read_receipts,"marketing_opt_in":obj.marketing_opt_in})
    def patch(self,request):
        obj,_=PrivacySetting.objects.get_or_create(user=request.user)
        for field in ("incognito","hide_online_status","hide_read_receipts","marketing_opt_in"):
            if field in request.data: setattr(obj,field,bool(request.data[field]))
        obj.save()
        return self.get(request)
