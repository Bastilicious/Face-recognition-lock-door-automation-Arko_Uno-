from django.db import models


class LockUnits(models.Model):
    lu_UnitNo = models.TextField(primary_key=True, max_length=25)
    lu_UnitDescription = models.TextField()
    lu_Status = models.BooleanField()
    lu_ipAddress = models.TextField()
    lu_currentLogs = models.JSONField()
    lu_logs = models.JSONField()

    def __str__(self):
        return self.lu_UnitNo + ": " + self.lu_UnitDescription


class POfficer(models.Model):

    PO_id = models.TextField(primary_key=True, max_length=25)
    PO_firstName = models.TextField(max_length=50)
    PO_lastName = models.TextField(max_length=25)
    PO_middleName = models.TextField(max_length=25)
    PO_rank = models.TextField()
    PO_image = models.JSONField()
    PO_nationality = models.TextField(max_length=25)
    PO_gender = models.TextField(max_length=15)

    PO_dateReg = models.DateField()
    PO_dateMod = models.DateField()
    PO_timeReg = models.TimeField()
    PO_timeMod = models.TimeField()

    PO_userName = models.TextField(max_length=50)
    PO_password = models.TextField()
    PO_userType = models.TextField()

    PO_email = models.EmailField()
    PO_phone = models.CharField(max_length=11)

    PO_address = models.JSONField()

    currentLogs = models.JSONField()
    logs_data = models.JSONField()

    def __str__(self):
        return self.PO_firstName + " " + self.PO_lastName


class Logs(models.Model):
    log_id = models.TextField(primary_key=True, max_length=25)
    LockUnits = models.ForeignKey(LockUnits, on_delete=models.CASCADE)
    POfficer = models.ForeignKey(POfficer, on_delete=models.CASCADE, related_name='logs_related')
    log_date = models.DateField()
    log_time = models.TimeField()
    log_clientIP = models.TextField()

    def __str__(self):
        return self.log_id + ": " + str(self.log_date)
