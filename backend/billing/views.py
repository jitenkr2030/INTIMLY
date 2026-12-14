from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from .models import SubscriptionPlan, Subscription
class PlanView(APIView):
    permission_classes=[permissions.AllowAny]
    def get(self,request):
        return Response([{"code":p.code,"name":p.name,"price_inr":p.price_inr,"period":p.billing_period,"entitlements":p.entitlements} for p in SubscriptionPlan.objects.filter(is_active=True)])
class SubscriptionView(APIView):
    def get(self,request):
        qs=Subscription.objects.filter(user=request.user).select_related("plan").order_by("-created_at")
        return Response([{"id":s.id,"plan":s.plan.name,"status":s.status,"created_at":s.created_at} for s in qs])
    def post(self,request):
        # Safe placeholder: checkout is not activated until a real provider is configured.
        plan=SubscriptionPlan.objects.filter(code=request.data.get("plan_code"),is_active=True).first()
        if not plan: return Response({"detail":"Plan not found."},status=404)
        if plan.price_inr:
            return Response({"detail":"Paid checkout provider is not configured. No payment was taken."},status=503)
        sub=Subscription.objects.create(user=request.user,plan=plan,status="active")
        return Response({"subscription_id":sub.id,"status":sub.status},status=201)
