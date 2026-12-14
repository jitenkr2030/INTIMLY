from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
User=get_user_model()
class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True, validators=[validate_password])
    accepted_terms=serializers.BooleanField(write_only=True)
    class Meta:
        model=User
        fields=("username","email","password","date_of_birth","accepted_terms")
    def validate_accepted_terms(self,v):
        if not v: raise serializers.ValidationError("You must accept the terms.")
        return v
    def validate_date_of_birth(self,v):
        from datetime import date
        if not v: raise serializers.ValidationError("Date of birth is required.")
        today=date.today()
        age=today.year-v.year-((today.month,today.day)<(v.month,v.day))
        if age<18: raise serializers.ValidationError("INTIMLY is restricted to adults aged 18+.")
        return v
    def create(self,validated_data):
        validated_data.pop("accepted_terms")
        password=validated_data.pop("password")
        user=User(**validated_data); user.set_password(password); user.save()
        return user
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=("id","username","email","date_of_birth","age_assurance_status","identity_status")
        read_only_fields=("id","age_assurance_status","identity_status")
