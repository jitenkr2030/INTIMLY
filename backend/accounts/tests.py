from datetime import date, timedelta
from django.test import TestCase
from rest_framework.test import APIClient
class RegistrationTests(TestCase):
    def test_underage_registration_rejected(self):
        c=APIClient()
        dob=date.today()-timedelta(days=17*365)
        r=c.post("/api/v1/auth/register/",{"username":"teen","email":"teen@example.com","password":"LongPassword!123","date_of_birth":dob.isoformat(),"accepted_terms":True},format="json")
        self.assertEqual(r.status_code,400)
