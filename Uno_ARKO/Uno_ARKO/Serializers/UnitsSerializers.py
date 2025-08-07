from rest_framework import serializers
from Uno_ARKO.models import LockUnits


class UnitListSerializer(serializers.ModelSerializer):
    class Meta:
        model = LockUnits
        fields = [
            'lu_UnitNo',
            'lu_UnitDescription',
            'lu_Status',
            'lu_ipAddress',
            'lu_currentLogs',
            'lu_logs'
        ]


class UpdateUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = LockUnits
        fields = [
            'lu_UnitDescription',
            'lu_ipAddress',
        ]


class UnitStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = LockUnits
        fields = [
            'lu_Status',
            'lu_currentLogs',
            'lu_logs'
        ]
