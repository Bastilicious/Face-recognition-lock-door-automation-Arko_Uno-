import random
from datetime import datetime

# Http Responses
from django.http import JsonResponse, HttpResponse
from rest_framework import status
from rest_framework.authtoken.admin import User
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view

# Models and serializers
from Uno_ARKO.Serializers.ArkUserSerializers import UserSerializer, UserLogSerializer, UserImageSerializer, UserListSerializer, UserTokenSerializer, ARKUser

# Authentications Session
# from rest_framework.authtoken.models import Token
# from rest_framework.permissions import IsAuthenticated

# cypher
from Uno_ARKO.CFunction.encryptor import encrypt, verify


@api_view(['POST'])
def registration(request):
    id_ar = ''
    if request.method == 'POST':

        while True:
            po_id = 'AR{0}'.format(str(random.randint(1000000, 9999999)))
            if ARKUser.objects.filter(AR_id=po_id).exists():
                pass
            else:
                id_ar = po_id
                break

        if (request.data['first_name'] == '' or
                request.data['middle_name'] == '' or
                request.data['last_name'] == '' or
                request.data['rank'] == '' or
                request.data['userName'] == '' or
                request.data['password'] == '' or
                request.data['re_password'] == '' or
                request.data['email'] == '' or
                request.data['phone'] == '' or
                request.data['country'] == '' or
                request.data['nationality'] == '' or
                request.data['gender'] == '' or
                request.data['region'] == '' or
                request.data['postal'] == '' or
                request.data['street'] == '' or
                request.data['barangay'] == '' or
                request.data['house'] == ''):

            return JsonResponse({'Error': status.HTTP_400_BAD_REQUEST})

        if ('first_name' in request.data and
                'middle_name' in request.data and
                'last_name' in request.data and
                'rank' in request.data and
                'userName' in request.data and
                'password' in request.data and
                're_password' in request.data and
                'email' in request.data and
                'phone' in request.data and
                'country' in request.data and
                'nationality' in request.data and
                'gender' in request.data and
                'region' in request.data and
                'postal' in request.data and
                'street' in request.data and
                'barangay' in request.data and
                'house' in request.data):
            pass
        else:
            return JsonResponse({'Error': status.HTTP_400_BAD_REQUEST})

    if ARKUser.objects.filter(AR_userName=request.data['userName']).exists():
        return JsonResponse({'Error': 'Username already exist'})
    if request.data['re_password'] == request.data['password']:

        if len(request.data['password']) > 6:
            current_datetime = datetime.now()
            po_data = {
                'AR_id': id_ar,
                'AR_firstName': request.data['first_name'],
                'AR_lastName': request.data['last_name'],
                'AR_middleName': request.data['middle_name'],
                'AR_rank': request.data['rank'],
                'AR_image': request.FILES['image'],
                'AR_nationality': request.data['nationality'],
                'AR_gender': request.data['gender'],
                "AR_birth": request.data["birth"],

                'AR_dateReg': current_datetime.strftime("%Y-%m-%d"),
                'AR_dateMod': current_datetime.strftime("%Y-%m-%d"),
                'AR_timeReg': current_datetime.time().strftime("%H:%M:%S"),
                'AR_timeMod': current_datetime.time().strftime("%H:%M:%S"),

                'AR_userName': request.data['userName'],
                'AR_password': encrypt(request.data['password']),
                'AR_userType': "officer",

                'AR_email': request.data['email'],
                'AR_phone': request.data['phone'],

                'email_verified': False,
                'phone_verified': True,
                'status': "unblocked",

                'AR_address': {
                    'house': request.data['house'],
                    'street': request.data['street'],
                    'barangay': request.data['barangay'],
                    'country': request.data['country'],
                    'postal': request.data['postal']
                },
            }

            serializer = UserSerializer(data=po_data)

            if serializer.is_valid():
                serializer.save()
                data = {
                    'id': id_ar,
                    'username': request.data['userName'],
                    'password': request.data['password'],
                    }

                token = token_user(data)
                return JsonResponse({'data': 'successfully created', 'token': token},
                                    status=status.HTTP_201_CREATED)
            else:
                return JsonResponse(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        else:
            return JsonResponse({'Error': 'Password must be at least 7 characters'}, status=status.HTTP_403_FORBIDDEN)
    else:
        return JsonResponse({'Error': 'Password did not match'}, status=status.HTTP_403_FORBIDDEN)


@api_view(['GET'])
def users(request, user_id):
    if request.method == 'GET':
        if ARKUser.objects.filter(AR_id=user_id).exists():
            data = ARKUser.objects.get(AR_id=user_id)
            serializer = UserListSerializer(data)
            return JsonResponse(serializer.data, status=status.HTTP_200_OK)
        else:
            return JsonResponse({"status": "not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
def users_list(request):

    if request.method == 'GET':
        data = ARKUser.objects.all()
        serializer = UserListSerializer(data, many=True)
        return JsonResponse(serializer.data, safe=False, status=status.HTTP_200_OK)


@api_view(['GET'])
def imahe_user(request, user_id):
    if request.method == 'GET':
        if ARKUser.objects.filter(AR_id=user_id).exists():
            ark_image = ARKUser.objects.get(AR_id=user_id).AR_image
            print(ark_image.size)
            content_type = "image/jpg"
            return HttpResponse(ark_image, content_type=content_type)
        else:
            return JsonResponse({'error': 'User not found'}, status=404)


@api_view(['POST'])
def user_login(request):
    # permission_classes = [IsAuthenticated]
    if request.method == 'POST':
        user = request.data["username"]
        passw = request.data["password"]

        if user != " " or passw != " ":
            if ARKUser.objects.filter(AR_userName=user).exists():
                ark_user = ARKUser.objects.get(AR_userName=user)
                if verify(passw, str(ark_user.AR_password)):
                    return JsonResponse({'auth': 'access granted',
                                         'id': ark_user.AR_id,
                                         'firstName': ark_user.AR_firstName,
                                         'middleName': ark_user.AR_middleName,
                                         'lastName': ark_user.AR_lastName,
                                         'age': "48",
                                         'gender': ark_user.AR_gender,
                                         'email': ark_user.AR_email,
                                         'rank': ark_user.AR_rank,
                                         },
                                        status=status.HTTP_201_CREATED)
                else:
                    return JsonResponse({'auth': 'incorrect password'}, status=status.HTTP_401_UNAUTHORIZED)
            else:
                return JsonResponse({'auth': 'Username Not Found'}, status=status.HTTP_401_UNAUTHORIZED)
        else:
            return JsonResponse({'auth': 'Empty Fields'}, status=status.HTTP_403_FORBIDDEN)


def token_user(data):
    serializer = UserTokenSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        user = User.objects.get(username=data['username'])
        user.set_password(data['password'])
        user.save()
        token = Token.objects.create(user=user)
        return token.key
    else:
        return "None"
