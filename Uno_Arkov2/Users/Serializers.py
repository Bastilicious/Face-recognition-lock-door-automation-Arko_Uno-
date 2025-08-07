from rest_framework import serializers
from .models import ARKUser
from rest_framework.authtoken.admin import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ARKUser
        fields = [
            "ARK_id",
            "middle_name",
            "User",
            "middle_name",
            "rank",
            "image",
            "nationality",
            "gender",
            "birth",
            "dateReg",
            "dateMod",
            "timeReg",
            "timeMod",
            "phone",
            "emailVerified",
            "phoneVerified",
            "address",
            "Log_devices",
            "verifications",
        ]


class UserTokenSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
        ]
