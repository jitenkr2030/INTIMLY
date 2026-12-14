from django.test import TestCase
from .models import UserReport
class SafetyModelTests(TestCase):
    def test_report_status_default(self):
        self.assertEqual(UserReport._meta.get_field('status').default,'open')
