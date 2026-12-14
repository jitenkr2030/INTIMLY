from rest_framework import serializers
from .models import UserProfile, FWBPreference
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields=("id","display_name","bio","city","country","languages","interests","gender_identity","pronouns","orientation","is_visible","is_paused")
        read_only_fields=("id",)
class PreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model=FWBPreference
        fields=("min_age","max_age","preferred_genders","preferred_cities","preferred_interests","communication_style","exclusivity_expectation","boundaries","distance_km","relationship_category")
        read_only_fields=("relationship_category",)
    def validate_min_age(self,v):
        if v<18: raise serializers.ValidationError("Preferences must be for adults aged 18+.")
        return v
