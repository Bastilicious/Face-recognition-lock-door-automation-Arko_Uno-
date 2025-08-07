from django.db import models


class LockUnits(models.Model):
    lu_UnitNo = models.TextField(primary_key=True, max_length=25)
    lu_UnitDescription = models.TextField()
    lu_Status = models.BooleanField()
    lu_ipAddress = models.TextField()
    lu_globalAddress = models.TextField()
    lu_currentLogs = models.JSONField()
    lu_logs = models.JSONField()

    def __str__(self):
        return self.lu_UnitNo + ": " + self.lu_UnitDescription


class ARKUser(models.Model):

    AR_id = models.TextField(primary_key=True, max_length=25)
    AR_firstName = models.TextField(max_length=50)
    AR_lastName = models.TextField(max_length=25)
    AR_middleName = models.TextField(max_length=25)
    AR_rank = models.TextField(max_length=25)
    AR_image = models.ImageField(upload_to='AR_images/')
    AR_nationality = models.TextField(max_length=25)
    AR_gender = models.TextField(max_length=15)
    AR_birth = models.DateField(max_length=15)

    AR_dateReg = models.DateField()
    AR_dateMod = models.DateField()
    AR_timeReg = models.TimeField()
    AR_timeMod = models.TimeField()

    AR_userName = models.TextField(max_length=50)
    AR_password = models.TextField()
    AR_userType = models.TextField()

    AR_email = models.EmailField()
    AR_phone = models.CharField(max_length=11)

    email_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)

    account_verification = models.JSONField()

    AR_address = models.JSONField()

    def __str__(self):
        return self.AR_firstName + " " + self.AR_lastName


    def __str__(self):
        return self.log_id + ": " + str(self.log_date)
