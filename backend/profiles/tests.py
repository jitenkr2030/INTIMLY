from django.test import TestCase
from .models import FWBPreference
class ProductRuleTests(TestCase):
    def test_category_is_fixed_fwb(self):
        self.assertEqual(FWBPreference._meta.get_field('relationship_category').default,'friends_with_benefits')
