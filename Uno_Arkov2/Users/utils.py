import hashlib, hmac, secrets, random
from datetime import datetime, timedelta
from random import randint
from django.core.mail import send_mail
from django.template.loader import render_to_string
from dateutil.parser import parse
from rest_framework.authtoken.admin import User
from rest_framework.authtoken.models import Token


RANKS = [
    {
        'rank-name': "PATROLMAN/PATROLWOMAN",
        'sub-name': 'PO1',
    },
    {
        'rank-name': "POLICE CORPORAL",
        'sub-name': 'PO2',
    },
    {
        'rank-name': "POLICE STAFF SERGEANT",
        'sub-name': 'PO3',
    },
    {
        'rank-name': "POLICE MASTER SERGEANT",
        'sub-name': 'SPO1',
    },
    {
        'rank-name': "POLICE MASTER SERGEANT",
        'sub-name': 'SPO2',
    },
    {
        'rank-name': "POLICE CHIEF MASTER SERGEANT",
        'sub-name': 'SPO3',
    },
    {
        'rank-name': "POLICE EXECUTIVE MASTER SERGEANT",
        'sub-name': 'SPO4',
    },
    {
        'rank-name': "POLICE LIEUTENANT",
        'sub-name': 'INSPECTOR',
    },
    {
        'rank-name': "POLICE CAPTAIN",
        'sub-name': 'SENIOR INSPECTOR',
    },
    {
        'rank-name': "POLICE MAJOR",
        'sub-name': 'CHIEF INSPECTOR',
    },
    {
        'rank-name': "POLICE LIEUTENANT COLONEL",
        'sub-name': 'SUPERINTENDENT',
    },
    {
        'rank-name': "POLICE COLONEL",
        'sub-name': 'SENIOR SUPERINTENDENT',
    },
    {
        'rank-name': "POLICE BRIGADIER GENERAL",
        'sub-name': 'CHIEF SUPERINTENDENT',
    },
    {
        'rank-name': "POLICE MAJOR GENERAL",
        'sub-name': 'DIRECTOR',
    },
    {
        'rank-name': "POLICE LIEUTENANT GENERAL",
        'sub-name': 'DEPUTY DIRECTOR GENERAL',
    },
    {
        'rank-name': "POLICE GENERAL",
        'sub-name': 'DIRECTOR GENERAL',
    },
]

CUSTODY = [
    {
        'name': "Investigation",
        'custodian': "Evidence Custodian"
    },
    {
        'name': "Human Resource Management",
        'custodian': "Record Custodian"
    },
    {
        'name': "Logistics",
        'custodian': "Equipment Custodian"
    },
]

OFFICE_TYPE = [
                "Police Regional Office",
                "Police Provincial Office",
                "Municipal Police Stations",
                "City Police Office",
                "City Police Stations",
               ]


def encrypt(password):
    key = b'heil-PULAS@!'
    password = password.encode('utf-8')
    h = hmac.new(key, password, hashlib.sha256)
    hmac_result = h.hexdigest()
    return hmac_result


def verify_password(passw, password):
    encrypted_password = encrypt(passw)
    return hmac.compare_digest(password, encrypted_password)


def check_password(old_password, new_password):
    new_password = encrypt(new_password)
    return hmac.compare_digest(new_password, old_password)


def calculate_age(birth_date):
    # Get the current date
    current_date = datetime.now()

    # Get the birth year and month/day
    birth_year = birth_date.year
    birth_month_day = (birth_date.month, birth_date.day)

    # Get the current year and month/day
    current_year = current_date.year
    current_month_day = (current_date.month, current_date.day)

    # Calculate age
    age = current_year - birth_year

    # Adjust age if birthday hasn't happened yet in the current year
    if current_month_day < birth_month_day:
        age -= 1

    return age


def send_otp(user_email, subjects, otp_code):

    html_message = render_to_string('otp_email.html', {'otp_code': otp_code})
    subject = subjects
    sender_email = 'arkoprojectinc@example.com'
    receiver_email = [user_email]
    send_mail(subject, '', sender_email, receiver_email, fail_silently=False, html_message=html_message)


def send_verification(user_email, subjects, token, username):
    html_message = render_to_string('verify_email.html', {'token': token, 'username': username})
    subject = subjects
    sender_email = 'arkoprojectinc@gmail.com'
    receiver_email = [user_email]
    send_mail(subject, '', sender_email, receiver_email, fail_silently=False, html_message=html_message)

    return token


def validate_verification(verification, context):

    current_time = datetime.now()
    time_difference = parse(verification['timeout']) - current_time
    otp_code = randint(100000, 999999)

    if time_difference.total_seconds() <= 0:

        if verification['attempts'] <= 5:
            verification['attempts'] += 1
            verification['expiration'] = str(current_time + timedelta(minutes=15))
            verification['OTP'] = otp_code

            return True, verification, otp_code
        else:
            verification['attempts'] = 0
            verification['timeout'] = str(current_time + timedelta(minutes=15))
            return False, verification, {"Min": 15, "Sec": 00}
    else:
        mins = parse(str(time_difference)).time().strftime("%M")
        sec = parse(str(time_difference)).time().strftime("%S")
        return False, verification, {"Min": mins, "Sec": sec}


def validate_verify(verification, otp, action):
    if otp == verification['OTP']:
        current_time = datetime.now()
        exp_time = parse(verification['expiration']) - current_time

        if exp_time.total_seconds() <= 0:
            return False, "expire"
        else:
            verification['expiration'] = str(current_time)
            verification['attempts'] = 0

            if not action == "login":
                verification['timeout'] = str(current_time)

            return True, verification
    else:
        return False, "xmatch"


def verification_login(verification):

    current_time = datetime.now()
    otp_code = randint(100000, 999999)

    if verification['attempts'] <= 5:
        verification['attempts'] = 0
        verification['expiration'] = str(current_time + timedelta(minutes=15))
        verification['OTP'] = otp_code
        return True, verification, otp_code
    else:
        verification['block'] = True
        return True, verification, "blocked"


def verify_login(verification, otp):
    if otp == verification['OTP']:
        current_time = datetime.now()
        exp_time = parse(verification['expiration']) - current_time
        if exp_time.total_seconds() <= 0:
            return False, "expire"
        else:
            verification['expiration'] = str(current_time)
            verification['attempts'] = 0
            return True, verification
    else:
        return False, "xmatch"


def check_token(token, username):
    key_id = Token.objects.get(key=token).user_id
    user = User.objects.get(id=key_id).username
    if user == username:
        return True
    else:
        return False
