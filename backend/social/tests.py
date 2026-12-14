from datetime import date
from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from profiles.models import UserProfile
from .models import UserLike, Match
User=get_user_model()
class MutualMatchTests(TestCase):
    def setUp(self):
        self.a=User.objects.create_user("alice",email="a@example.com",password="LongPassword!123",date_of_birth=date(1990,1,1),age_assurance_status="verified")
        self.b=User.objects.create_user("bob",email="b@example.com",password="LongPassword!123",date_of_birth=date(1991,1,1),age_assurance_status="verified")
        UserProfile.objects.create(user=self.a,display_name="Alice")
        UserProfile.objects.create(user=self.b,display_name="Bob")
    def test_mutual_like_creates_match(self):
        UserLike.objects.create(actor=self.b,target=self.a)
        c=APIClient(); c.force_authenticate(self.a)
        r=c.post("/api/v1/discovery/like/",{"target_id":str(self.b.id)},format="json")
        self.assertEqual(r.status_code,201)
        self.assertTrue(r.data["matched"])
        self.assertEqual(Match.objects.count(),1)
