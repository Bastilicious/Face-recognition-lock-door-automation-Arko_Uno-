from rest_framework import serializers
from PULAS.models import LockUnits, POfficer, Logs


class LockUnitsSerializer(serializers.ModelSerializer):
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


class POfficerSerializer(serializers.ModelSerializer):
    class Meta:
        model = POfficer
        fields = [
            'PO_id',
            'PO_firstName',
            'PO_lastName',
            'PO_middleName',
            'PO_rank',
            'PO_image',
            'PO_nationality',
            'PO_gender',
            'PO_dateReg',
            'PO_dateMod',
            'PO_timeReg',
            'PO_timeMod',
            'PO_userName',
            'PO_password',
            'PO_userType',
            'PO_email',
            'PO_phone',
            'PO_address',
            'currentLogs',
            'logs_data',
        ]


class OfficerListSerializer(serializers.ModelSerializer):
    class Meta:
        model = POfficer
        fields = [
            'PO_id',
            'PO_firstName',
            'PO_lastName',
            'PO_middleName',
            'PO_rank',
            'PO_image',
            'PO_nationality',
            'PO_gender',
            'PO_dateReg',
            'PO_dateMod',
            'PO_timeReg',
            'PO_timeMod',
            'PO_userType',
            'PO_email',
            'PO_phone',
            'PO_address',
            'currentLogs',
            'logs_data',
        ]


class LogsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Logs
        fields = [
            'log_id',
            # 'LockUnits',
            # 'POfficer',
            'log_date',
            'log_time',
            'log_clientIP',
        ]
