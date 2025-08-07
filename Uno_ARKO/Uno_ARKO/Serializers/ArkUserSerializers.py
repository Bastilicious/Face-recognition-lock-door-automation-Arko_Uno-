from rest_framework import serializers
from Uno_ARKO.models import ARKUser
from rest_framework.authtoken.admin import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ARKUser
        fields = [
            'AR_id',
            'AR_firstName',
            'AR_lastName',
            'AR_middleName',
            'AR_rank',
            'AR_image',
            'AR_nationality',
            'AR_gender',
            'AR_dateReg',
            'AR_dateMod',
            'AR_timeReg',
            'AR_timeMod',
            'AR_userName',
            'AR_password',
            'AR_userType',
            'AR_email',
            'AR_phone',
            "AR_birth",
            'email_verified',
            'phone_verified',
            "AR_address",
            'status',
        ]


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = ARKUser
        fields = [
            'AR_id',
            'AR_firstName',
            'AR_lastName',
            'AR_middleName',
            'AR_rank',
            'AR_image',
            'AR_nationality',
            'AR_gender',
            'AR_dateReg',
            'AR_dateMod',
            'AR_timeReg',
            'AR_timeMod',
            'AR_userType',
            'AR_email',
            'AR_phone',
            "AR_birth",
            "AR_address",
            'email_verified',
            'phone_verified',
            'status',
        ]


class UserTokenSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'password',
        ]


class UserImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ARKUser
        fields = [
            'AR_id',
            'AR_image',
            'AR_dateMod',
            'AR_timeMod',
        ]


class UserLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ARKUser
        fields = [
            'AR_id',
        ]


class UserVerifiedSerializer(serializers.ModelSerializer):
    class Meta:
        model = ARKUser
        fields = [
            'AR_userType',
            'AR_email',
            'AR_phone',
            'email_verified',
            'phone_verified',
            'status',
        ]
