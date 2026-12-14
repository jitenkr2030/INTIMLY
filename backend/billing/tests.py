from django.test import TestCase
from .models import SubscriptionPlan
class BillingTests(TestCase):
    def test_plan_has_inr_price(self):
        self.assertEqual(SubscriptionPlan._meta.get_field('price_inr').default,0)
