import string
from datetime import datetime, timedelta
from random import randint, choices
from secrets import token_urlsafe
from dateutil.parser import parse
from django.core.serializers import serialize

from .utils import (calculate_age, send_otp, send_verification, verify_password, check_password, validate_verify,
                    encrypt, validate_verification, check_token, CUSTODY, RANKS)

# Http Responses
from django.http import JsonResponse, HttpResponse
from rest_framework import status
from django.shortcuts import render

# Models and serializers
from .models import ARKUser, Vouchers, Offices, Pending
from .Serializers import UserSerializer, UserTokenSerializer
from rest_framework.authtoken.admin import User
from rest_framework.authtoken.models import Token

# Authentications Session
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication, TokenAuthentication

from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator

office_requirements = ['office_name', 'office_type', 'office_address']

registration_requirements = ['first_name', 'middle_name', 'last_name', 'rank', 'username', 'password', 'birth',
                             're_password', 'email', 'phone', 'country', 'nationality', 'gender', 'region', 'postal',
                             'street', 'barangay', 'house', 'image', 'office']

voucher_requirements = ['ark_username', 'client_name', 'office']


@api_view(['POST'])
def add_office(request):

    if request.method == 'POST':

        for office in office_requirements:
            if office not in request.data:
                return JsonResponse({'detail': f'Missing {office} field'}, status=400)
            if request.data[office] == "":
                return JsonResponse({'detail': f'Empty {office} field'}, status=400)

        if Offices.objects.filter(office_name=request.data["office_name"].upper()).exists():
            return JsonResponse({'detail': f'{request.data["office_name"].upper()} already exists'}, status=400)

        now = datetime.now()
        month = now.strftime("%m")
        year = now.year

        while True:
            number = str(randint(100000, 999999))
            ids = f'{month}{year}{number}-ST'
            if Offices.objects.filter(office_id=ids).exists():
                pass
            else:
                office_id = ids
                break

        Offices.objects.create(
            office_id=office_id,
            office_name=request.data['office_name'].upper(),
            office_type=request.data['office_type'],
            office_address=request.data['office_address']
        )

        return JsonResponse({"id": office_id}, status=200)

    return JsonResponse({"detail": "400 Bad Request"}, status=400)


@api_view(['POST'])
@authentication_classes([SessionAuthentication, TokenAuthentication])
@permission_classes([IsAuthenticated])
def create_voucher(request):

    if request.method == 'POST':
        for req in voucher_requirements:
            if req not in request.data:
                return JsonResponse({'detail': f"Missing {req} field", "status": 403}, status=40)

        if not Offices.objects.filter(office_id=request.data['office']).exists():
            return JsonResponse({'detail': "Office does not exist", "status": 404}, status=404)

        username = request.data["ark_username"]

        if not User.objects.filter(username=username).exists():
            return JsonResponse({'detail': "Unauthorized Access", "status": 401}, status=401)

        auth_token = request.headers.get('Authorization').split(" ")[1]
        if not check_token(auth_token, username):
            return JsonResponse({'detail': "Token does not match the provided username", "status": 403}, status=403)

        office = Offices.objects.get(office_id=request.data['office'])
        user = User.objects.get(username=username)
        user_ = ARKUser.objects.get(User_id=user.id)
        incharge = user.first_name + " " + user.last_name
        current_datetime = datetime.now()
        month = current_datetime.strftime("%m")
        year = current_datetime.year

        while True:
            url_safe_characters = string.ascii_uppercase + string.digits + '-_.~'
            random_string = ''.join(choices(url_safe_characters, k=6))
            ids = f'{month}{year}{random_string}'
            if Vouchers.objects.filter(voucher_id=ids).exists():
                pass
            else:
                id_vs = ids
                break

        Vouchers.objects.create(
            voucher_id=id_vs,
            ARKUser=user_,
            person_incharge=incharge,
            client_name=request.data["client_name"],
            Offices=office,
            date_issues=current_datetime.strftime("%Y-%m-%d"),
            time_issues=current_datetime.time().strftime("%H:%M:%S"),
            expiration=str(current_datetime + timedelta(minutes=90))
        )

        return JsonResponse({"detail": "Vouchers successfully created", "code": random_string, "status": 200},
                            status=200)

    return JsonResponse({'detail': "404 not found", "status": 404}, status=404)


@api_view(['POST'])
def registration(request, voucher):
    if request.method == 'POST':

        current_datetime = datetime.now()
        month = current_datetime.strftime("%m")
        year = current_datetime.year
        code = f"{month}{year}{voucher}"

        if not Vouchers.objects.filter(voucher_id=code).exists():
            return JsonResponse("404 Not Found", safe=False, status=404)

        voucher = Vouchers.objects.get(voucher_id=code)

        exp_time = parse(voucher.expiration) - current_datetime
        if exp_time.total_seconds() <= 0:
            return JsonResponse("404 Not Found", safe=False, status=404)

        for r in registration_requirements:
            if r == '' and r not in request.data:
                return JsonResponse({'Error': f"Missing Field {r}", "status": 400}, status=status.HTTP_400_BAD_REQUEST)

        if request.data["password"] != request.data["re_password"]:
            return JsonResponse({'detail': "Passwords do not match", "status": 400}, status=status)

        read_image = request.FILES['image']
        image_size = read_image.size
        validator = FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'gif', 'tiff', 'jfif'])

        if not Offices.objects.filter(office_id=request.data["office"]).exists():
            return JsonResponse({"detail": "Office does not exist", "status": 404}, status=404)

        office = Offices.objects.get(office_id=request.data["office"])

        try:
            validator(request.FILES['image'])
        except ValidationError:
            return JsonResponse({'Error': 'File extension not supported'}, status=400)

        if image_size / 1000 > 5000:
            return JsonResponse({'Error': f'Image size {image_size / 1000} mb is too large. Minimum size 5MB.'},
                                status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=request.data['username']).exists():
            return JsonResponse({'Detail': 'Username already exist'}, status=400)

        while True:
            number = str(randint(100000, 999999))
            ids = f'{month}{year}{number}-PE'
            if Pending.objects.filter(request_id=ids).exists():
                pass
            else:
                id_re = ids
                break
        if not isinstance(request.data['rank'], int):
            ranking = int(request.data['rank'])

        Pending.objects.create(
            request_id=id_re,
            first_name=request.data['first_name'],
            middle_name=request.data['middle_name'],
            last_name=request.data['last_name'],
            Vouchers=voucher,
            Offices=office,
            address=request.data['birth'],
            rank=ranking,
            gender=request.data['gender'],
            image=request.FILES['image'],
            nationality=request.data['nationality'],
            birth_date=request.data['birth'],
            email=request.data['email'],
            phone=request.data['phone'],
            username=request.data['username'],
            password=request.data['password'],
        )

        voucher.expiration = str(current_datetime)
        voucher.save()

        return JsonResponse({"detail": "Registration successfully created... "
                                       "Wait for official approval of your account", }, status=201)


@api_view(['POST'])
def officer_approval(request):
    if request.method == 'POST':
        office = Offices.objects.get(office_id=request.data['office'])
        current_datetime = datetime.now()
        user = User.objects.create(
            username=request.data['userName'],
            first_name=request.data['first_name'],
            last_name=request.data['last_name'],
            password=encrypt(request.data['password']),
            email=request.data['email'],
            is_staff=True
        )
        month = current_datetime.strftime("%m")
        year = current_datetime.year

        while True:
            number = str(randint(100000, 999999))
            ids = f'{month}{year}{number}-AR'
            if ARKUser.objects.filter(ARK_id=ids).exists():
                pass
            else:
                id_ar = ids
                break

        token = token_urlsafe(24)
        ARKUser.objects.create(
            ARK_id=id_ar,
            User=user,
            Offices=office,
            middle_name=request.data['middle_name'],
            rank=request.data['rank'],
            image=request.FILES['image'],
            nationality=request.data['nationality'],
            gender=request.data['gender'],
            birth=request.data['birth'],

            dateReg=current_datetime.strftime("%Y-%m-%d"),
            dateMod=current_datetime.strftime("%Y-%m-%d"),
            timeReg=current_datetime.time().strftime("%H:%M:%S"),
            timeMod=current_datetime.time().strftime("%H:%M:%S"),

            phone=request.data['phone'],
            emailVerified=False,
            phoneVerified=False,

            address={
                'house': request.data['house'],
                'street': request.data['street'],
                'barangay': request.data['barangay'],
                'country': request.data['country'],
                'postal': request.data['postal']
            },
            Log_devices={},
            verifications={
                'token_email': token,
                'login': {
                    "OTP": 000000,
                    "expiration": str(current_datetime),
                    "attempts": 0,
                    "block": False
                },
                'forgot': {
                    "OTP": 000000,
                    "expiration": str(current_datetime),
                    "attempts": 0,
                    "timeout": str(current_datetime),
                },
                'account': {
                    "OTP": 000000,
                    "expiration": str(current_datetime),
                    "attempts": 0,
                    "timeout": str(current_datetime),
                },
                'unblock': {
                    "OTP": 000000,
                    "expiration": str(current_datetime),
                    "attempts": 0,
                    "timeout": str(current_datetime),
                },
                'changepass': {
                    "OTP": 000000,
                    "expiration": str(current_datetime),
                    "attempts": 0,
                    "timeout": str(current_datetime),
                    "new_password": "",
                },
                'updateEmail': {
                    "OTP": 000000,
                    "expiration": str(current_datetime),
                    "attempts": 0,
                    "timeout": str(current_datetime),
                    "new_email": "",
                },
                'updateUsername': {
                    "OTP": 000000,
                    "expiration": str(current_datetime),
                    "attempts": 0,
                    "timeout": str(current_datetime),
                    "new_username": "",
                },
            },
        )
        Token.objects.create(user=user)
        send_verification(request.data["email"], "Email Verification", token, request.data["userName"])
        return JsonResponse({"detail": "New user added"}, status=status.HTTP_201_CREATED)
    else:
        return JsonResponse({'Error': 'Password did not match'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'GET'])
def verify_email(request, token):
    if request.method == 'PUT' or request.method == 'GET':
        if "username" not in request.GET:
            return render(request, '400.html', status=400)
        username = request.GET.get("username")
        if not User.objects.filter(username=username).exists():
            return render(request, '404.html', status=404)

        user_ = User.objects.get(username=username)
        user = ARKUser.objects.get(User_id=user_.id)
        token_email = user.verifications["token_email"]
        if token_email != token or token_email == "":
            return render(request, '404.html', status=404)
        else:
            user.emailVerified = True
            user.verifications["token_email"] = ""
            user.save()
            return render(request, 'thankyou.html', context={"username": username}, status=200)


@api_view(['POST'])
def account_verification(request):
    if request.method == 'POST':
        username = request.data['username']

        if User.objects.filter(username=username).exists():
            user_ = User.objects.get(username=username)
            user = ARKUser.objects.get(User=user_.id)
            if not user.emailVerified:
                return JsonResponse({'detail': 'Email is not verified', 'status': '403'},
                                    status=status.HTTP_403_FORBIDDEN)

            verifications = user.verifications["account"]
            result, data, info = validate_verification(verifications, "account")
            if result:
                user.verifications["account"] = data
                send_otp(user_.email, "Account Verification", info)
                user.save()
                return JsonResponse({'detail': 'An email is sent to your email account enter OTP',
                                     'status': '200'}, status=200)
            else:
                return JsonResponse({'detail': f'Maximum 5 request achieve... Wait {info["Min"]} minute/s and'
                                               f' {info["Sec"]} before resending OTP...', 'status': '408'},
                                    status=408)
        else:
            return JsonResponse({'detail': 'Username does not exist', 'status': '408'}, status=400)


@api_view(['PUT'])
def account_verify(request):
    if request.method == 'PUT':
        username = request.data['username']
        user_ = User.objects.get(username=username)
        if User.objects.filter(username=username).exists():
            otp = request.data['OTP']
            user = ARKUser.objects.get(User=user_.id)

            if isinstance(otp, str):
                otp = int(otp)

            if not user.emailVerified:
                return JsonResponse({'detail': 'Email is not verified', 'status': '403'}, status=403)

            verifications = user.verifications["account"]
            result, data = validate_verify(verifications, otp, "account")

            if result:
                user.verifications["account"] = data
                user_token = User.objects.get(username=username)
                token, created = Token.objects.get_or_create(user=user_token)
                user.save()
                return JsonResponse({'detail': token.key, 'status': '200'}, status=200)
            else:
                if data == "expire":
                    return JsonResponse({'detail': 'OTP is expired', 'status': '403'}, status=403)
                else:
                    return JsonResponse({'detail': 'OTP does not match', 'status': '400'}, status=400)
        else:
            return JsonResponse({'detail': 'Username not found', 'status': '408'}, status=404)


@api_view(['POST'])
@authentication_classes([SessionAuthentication, TokenAuthentication])
@permission_classes([IsAuthenticated])
def verification(request, action):

    if request.method == 'POST':

        paths = ['login', 'unblock', 'forgot', 'changepass']
        if action == '' and action not in paths:
            return JsonResponse({'Error': "Page Not Found", "status": 404}, status=404)

        if 'username' not in request.data:
            return JsonResponse({'detail': "Missing Field username", "status": 400}, status=400)

        username = request.data["username"]

        subject = ""

        if User.objects.filter(username=username).exists():
            user_ = User.objects.get(username=username)
            user = ARKUser.objects.get(User=user_.id)

            auth_token = request.headers.get('Authorization').split(" ")[1]
            print(auth_token)
            if not check_token(auth_token, username):
                return JsonResponse({'detail': "Token does not match the provided username", "status": 403}, status=403)

            verifications = user.verifications[action]

            if not action == "unblock":
                if not action == "forgot":
                    if user.verifications["login"]["block"]:
                        return JsonResponse({"detail": "Account has been blocked... Maximum 5 attempts achieved",
                                             "status": "403"}, status=403)

            context = {}

            # Login
            if action == "login":
                if 'password' not in request.data:
                    return JsonResponse({'detail': "Missing Field password", "status": 400}, status=400)

                if verify_password(request.data["password"], user_.password):
                    if user.verifications[action]["attempts"] >= 5:
                        user.verifications[action]["block"] = True
                        user.verifications[action]["attempts"] = 0
                        user.verifications[action]["expiration"] = str(datetime.now())
                        user.save()
                        return JsonResponse({"detail": "Account has been blocked... Maximum 5 attempts achieved",
                                             "status": "403"}, status=403)
                    else:
                        otp_code = randint(100000, 999999)
                        user.verifications[action]["attempts"] += 1
                        user.verifications[action]['expiration'] = str(datetime.now() + timedelta(minutes=15))
                        user.verifications[action]["OTP"] = otp_code
                        user.save()
                        send_otp(user_.email, "Login Verification", otp_code)
                        return JsonResponse({'detail': 'An email is sent to your email account enter OTP',
                                             'status': '200'}, status=200)
                else:
                    user.verifications[action]["attempts"] += 1
                    user.save()
                    return JsonResponse({'detail': "Password Incorrect", "status": 400}, status=400)
            # Unblock
            if action == "unblock":
                if not user.verifications["login"]["block"]:
                    return JsonResponse({"detail": "Account is not block", "status": 403}, status=403)
                subject = "Unblock Account"
            # Forgot Password
            if action == "forgot":
                subject = "Forgot Account"
            # Change Password
            if action == "changepass":
                if ("re_password" not in request.data or "new_password" not in request.data
                        or "old_password" not in request.data):
                    return JsonResponse({'detail': "Missing Field", "status": 400}, status=400)
                if request.data["re_password"] != request.data["new_password"]:
                    return JsonResponse({'detail': "Password did not match", "status": 400}, status=400)
                if not verify_password(request.data["old_password"], user_.password):
                    return JsonResponse({'detail': "You input the wrong password", "status": 400}, status=400)
                if check_password(user_.password, request.data["new_password"]):
                    return JsonResponse({'detail': "You input the same password", "status": 400}, status=400)
                if len(request.data["new_password"]) < 7:
                    return JsonResponse({'detail': "Password should have at least 7 characters",
                                         "status": 400}, status=400)
                user.verifications[action]["new_password"] = request.data["new_password"]
                subject = "Change Password"

            # Update Email
            if action == "updateEmail":
                pass

            # Update Username
            if action == "updateUsername":
                pass

            result, data, info = validate_verification(verifications, context)

            if result:
                user.verifications[action] = data
                send_otp(user_.email, subject, info)
                user.save()
                return JsonResponse({'detail': 'An email is sent to your email account enter OTP',
                                     'status': '200'}, status=200)
            else:
                return JsonResponse({'detail': f'Maximum 5 request achieve... Wait {info["Min"]} minute/s and'
                                               f' {info["Sec"]} before resending OTP...', 'status': '408'},
                                    status=408)
        else:
            return JsonResponse({'detail': 'Username does not exist'}, status=404)


@api_view(['POST', 'PUT'])
@authentication_classes([SessionAuthentication, TokenAuthentication])
@permission_classes([IsAuthenticated])
def verify(request, action):

    paths = ['login', 'unblock', 'forgot', 'changepass']
    if action == '' and action not in paths:
        return JsonResponse({'Error': "Page Not Found", "status": 404}, status=404)

    username = request.data["username"]
    if not User.objects.filter(username=username).exists():
        return JsonResponse({'detail': 'Username does not exist', 'status': '404'}, status=404)
    auth_token = request.headers.get('Authorization').split(" ")[1]
    if not check_token(auth_token, username):
        return JsonResponse({'detail': "Token does not match the provided username", "status": 403}, status=403)

    otp = request.data['otp']

    user_ = User.objects.get(username=username)
    user = ARKUser.objects.get(User_id=user_.id)

    if not action == "unblock":
        if user.verifications["login"]["block"]:
            return JsonResponse({"detail": "Account has been blocked... Maximum 5 attempts achieved",
                                 "status": "403"}, status=403)

    if "username" not in request.data or "otp" not in request.data:
        return JsonResponse({'Error': f"Missing Field", "status": 400}, status=status.HTTP_400_BAD_REQUEST)

    verifications = user.verifications[action]
    result, data = validate_verify(verifications, otp, action)

    if result:
        # Login
        if action == "login":
            info = {
                'username': username,
                'firstName': user_.first_name,
                'middleName': user.middle_name,
                'lastName': user_.last_name,
                'age': calculate_age(user.birth),
                'gender': user.gender,
                'email': user_.email,
                'image': str(user.image),
                'rank': user.rank,
            }
            user.verifications[action] = data
            user.save()
            return JsonResponse({"detail": "Login Successful", "data": info, "status": 200}, status=200)
        # Unblock
        if action == "unblock":
            user.verifications["login"]["block"] = False
            user.verifications[action] = data
            user.save()
            return JsonResponse({"detail": "Account is unblocked", "status": 200}, status=200)
        # Forgot Password
        if action == "forgot":
            data["token"] = token_urlsafe(24)
            user.verifications[action] = data
            user.save()
            return JsonResponse({"detail": "Proceed change password", "data": data["token"], "status": 200},
                                status=200)
        # Change Password
        if action == "changepass":
            user_.password = encrypt(data["new_password"])
            data["new_password"] = ""
            user.verifications[action] = data
            user.save()
            user_.save()
            return JsonResponse({"detail": "Password have been Change", "status": 200},
                                status=200)
        # Update Email
        if action == "updateEmail":
            pass
        # Update Username
        if action == "updateUsername":
            pass
    else:
        if data == "expire":
            return JsonResponse({'detail': 'OTP is expired', 'status': '403'}, status=403)
        else:
            return JsonResponse({'detail': 'OTP does not match', 'status': '400'}, status=400)


@api_view(['PUT'])
@authentication_classes([SessionAuthentication, TokenAuthentication])
@permission_classes([IsAuthenticated])
def change_password(request, token):

    if request.method == "PUT":
        if "username" not in request.data or "re_password" not in request.data or "password" not in request.data:
            return JsonResponse({'detail': "Missing Field username", "status": 400}, status=400)

        username = request.data["username"]
        if not User.objects.filter(username=username).exists():
            return JsonResponse({'detail': 'Username does not exist', 'status': '404'}, status=404)
        auth_token = request.headers.get('Authorization').split(" ")[1]
        if not check_token(auth_token, username):
            return JsonResponse({'detail': "Token does not match the provided username", "status": 403}, status=403)

        user_ = User.objects.get(username=username)
        user = ARKUser.objects.get(User_id=user_.id)
        verifications = user.verifications["forgot"]

        if verifications["token"] == "" or verifications["token"] != token:
            return JsonResponse({"detail": "Unauthorized access", "status": '401'}, status=401)
        if request.data["password"] != request.data["re_password"]:
            return JsonResponse({"detail": "Password Do not match", "status": '400'}, status=400)

        user.verifications["forgot"]["token"] = ""
        user_.password = encrypt(request.data["password"])
        user.save()
        user_.save()
        return JsonResponse({"detail": "Password changed successfully", "status": '200'}, status=200)


@api_view(['GET'])
def users(request, username):
    if request.method == 'GET':
        if User.objects.filter(username=username).exists():
            # Get on models
            user_ = User.objects.get(username=username)
            user_info = ARKUser.objects.get(User_id=user_.id)
            # Serialize data
            info = UserSerializer(instance=user_info)
            user = UserTokenSerializer(instance=user_)
            # Join data
            infos = info.data
            infos.update(user.data)
            # Remove, additions, updates
            if "password" in infos:
                del infos["password"]
            infos["age"] = calculate_age(datetime.strptime(infos["birth"], '%Y-%m-%d'))

        return JsonResponse(infos, safe=False, status=status.HTTP_200_OK)
    else:
        return JsonResponse({"status": "not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
def users_list(request):
    if request.method == 'GET':
        # Get on models
        user_ = User.objects.all()
        user_info = ARKUser.objects.all()
        # Serialize data
        info = UserSerializer()
        user = UserTokenSerializer()
        # Join data
        infos = info.data
        infos.update(user.data)
        # Remove, additions, updates
        if "password" in infos:
            del infos["password"]
        infos["age"] = calculate_age(datetime.strptime(infos["birth"], '%Y-%m-%d'))
        return JsonResponse(user.data, safe=False, status=status.HTTP_200_OK)


@api_view(['GET'])
def imahe(request, username):
    if request.method == 'GET':
        if User.objects.filter(username=username).exists():
            user_info = User.objects.get(username=username)
            ark_image = ARKUser.objects.get(User_id=user_info.id).image
            content_type = "image/jpg"
            return HttpResponse(ark_image, content_type=content_type)
        else:
            return JsonResponse({'error': 'User not found'}, status=404)
