from django.core.validators import FileExtensionValidator
from django.db import models
from rest_framework.authtoken.admin import User


class Offices(models.Model):
    office_id = models.TextField(max_length=50, primary_key=True, unique=True)
    office_name = models.CharField(max_length=75, null=False, blank=False)
    office_type = models.IntegerField(null=False, blank=False)
    office_address = models.TextField(max_length=100, null=False, blank=False)


class ARKUser(models.Model):

    objects = None
    ARK_id = models.TextField(max_length=40, primary_key=True, unique=True, null=False, blank=False)
    User = models.ForeignKey(User, max_length=60, on_delete=models.CASCADE, null=False, blank=False)
    Offices = models.ForeignKey(Offices, max_length=60, on_delete=models.CASCADE, null=False, blank=False)
    middle_name = models.TextField(max_length=25, null=False, blank=False)
    rank = models.IntegerField(null=False, blank=False)
    image = models.ImageField(upload_to='images/',
                              validators=[FileExtensionValidator(['jpg', 'jpeg', 'png', 'gif', 'tiff', 'jfif'])],
                              null=False, blank=False)
    nationality = models.TextField(max_length=25, null=False, blank=False)
    gender = models.TextField(max_length=15, null=False, blank=False)
    birth = models.DateField(max_length=30, null=False, blank=False)

    dateReg = models.DateField(null=False, blank=False)
    dateMod = models.DateField(null=False, blank=False)
    timeReg = models.TimeField(null=False, blank=False)
    timeMod = models.TimeField(null=False, blank=False)

    phone = models.CharField(max_length=11, null=False, blank=False)

    emailVerified = models.BooleanField(default=False, null=False, blank=False)
    phoneVerified = models.BooleanField(default=False, null=False, blank=False)

    address = models.JSONField(default=dict)
    Log_devices = models.JSONField(default=dict)
    verifications = models.JSONField(default=dict)

    def __str__(self):
        return self.ARK_id


class Vouchers(models.Model):

    voucher_id = models.TextField(max_length=50, primary_key=True, unique=True)
    ARKUser = models.ForeignKey(ARKUser, on_delete=models.CASCADE)
    person_incharge = models.TextField(max_length=50, null=False, blank=False)
    client_name = models.TextField(max_length=50, null=False, blank=False)
    Offices = models.ForeignKey(Offices, on_delete=models.CASCADE)
    date_issues = models.DateField(max_length=25, null=False, blank=False)
    time_issues = models.TimeField(max_length=25, null=False, blank=False)
    expiration = models.TextField(max_length=75, null=False, blank=False)


class Pending(models.Model):

    request_id = models.TextField(max_length=50, primary_key=True, unique=True)
    first_name = models.TextField(max_length=50, null=False, blank=False)
    middle_name = models.TextField(max_length=50, null=False, blank=False)
    last_name = models.TextField(max_length=50, null=False, blank=False)
    Vouchers = models.ForeignKey(Vouchers, on_delete=models.CASCADE)
    Offices = models.ForeignKey(Offices, on_delete=models.CASCADE)
    address = models.TextField(max_length=100, null=False, blank=False)
    rank = models.IntegerField(null=False, blank=False)
    gender = models.TextField(max_length=10, null=False, blank=False)
    image = models.ImageField(upload_to='pending/',
                              validators=[FileExtensionValidator(['jpg', 'jpeg', 'png', 'gif', 'tiff', 'jfif'])],
                              null=False, blank=False)
    nationality = models.TextField(max_length=50, null=False, blank=False)
    birth_date = models.DateField(max_length=25, null=False, blank=False)
    email = models.EmailField(null=False, blank=False)
    phone = models.CharField(max_length=11)
    username = models.TextField(max_length=50, null=False, blank=False)
    password = models.TextField(max_length=50, null=False, blank=False)
    status = models.BooleanField(default=False)
