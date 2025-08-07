import random
from datetime import datetime

# Http Responses
from django.shortcuts import redirect
from django.http import JsonResponse
from rest_framework import status


# Models and serializers
from .models import LockUnits, POfficer
from .serializers import LockUnitsSerializer, POfficerSerializer, OfficerListSerializer

# Authentications Session
from rest_framework.decorators import api_view
# from rest_framework.authtoken.models import Token
# from rest_framework.permissions import IsAuthenticated

#cypher
from .CFunction.encryptor import verify, encrypt
# from .CFunction.clientip import get_client_ip


@api_view(['GET'])
def default_view(request):
    return redirect('https://www.youtube.com/watch?v=xVWeRnStdSA')


@api_view(['POST'])
def units_add_list(request):
    if request.method == 'POST':

        units = {
            'lu_UnitNo': request.data['lu_UnitNo'],
            'lu_UnitDescription': request.data['lu_UnitDescription'],
            'lu_Status': request.data['lu_Status'],
            'lu_ipAddress': request.data['lu_ipAddress'],
            'lu_currentLogs': {},
            'lu_logs': {}
        }

        serializer = LockUnitsSerializer(data=units)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return JsonResponse(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    else:
        return JsonResponse(data={'Method': 'not allowed'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)


@api_view(['GET'])
def units_list(request):
    if request.method == 'GET':
        units = LockUnits.objects.all()
        serializer = LockUnitsSerializer(units, many=True)
        return JsonResponse(serializer.data, safe=False)
    else:
        return JsonResponse(data={'Method': 'not allowed'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)


@api_view(['GET'])
def unit(request, lu_unit_no):
    if request.method == 'GET':
        if LockUnits.objects.filter(lu_UnitNo=lu_unit_no).exists():
            data = LockUnits.objects.get(lu_UnitNo=lu_unit_no)
            return JsonResponse({'status': data.lu_Status}, status=status.HTTP_200_OK)
        else:
            return JsonResponse({'data': 'no data exist'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['PUT'])
def up_door_status(request, unit_id):
    if request.method == 'PUT':
        if LockUnits.objects.filter(lu_UnitNo=unit_id).exists():
            data = LockUnits.objects.get(lu_UnitNo=unit_id)
            serializer = LockUnitsSerializer(data, data=request.data)
            if serializer.is_valid():
                serializer.save()
            return JsonResponse(serializer.data, status=status.HTTP_200_OK)
        else:
            return JsonResponse({'data': 'no data exist'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
def officer_registration(request):
    id_po = ''
    if request.method == 'POST':

        while True:
            po_id = 'PO{0}'.format(str(random.randint(1000000, 9999999)))
            if POfficer.objects.filter(PO_id=po_id).exists():
                pass
            else:
                id_po = po_id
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

    if POfficer.objects.filter(PO_userName=request.data['userName']).exists():
        return JsonResponse({'Error': 'Username already exist'})

    if request.data['re_password'] == request.data['password']:

        if len(request.data['password']) > 6:
            current_datetime = datetime.now()
            po_data = {
                'PO_id': id_po,
                'PO_firstName': request.data['first_name'],
                'PO_lastName': request.data['last_name'],
                'PO_middleName': request.data['middle_name'],
                'PO_rank': request.data['rank'],
                'PO_image': {},
                'PO_nationality': request.data['nationality'],
                'PO_gender': request.data['gender'],

                'PO_dateReg': current_datetime.strftime("%Y-%m-%d"),
                'PO_dateMod': current_datetime.strftime("%Y-%m-%d"),
                'PO_timeReg': current_datetime.time().strftime("%H:%M:%S"),
                'PO_timeMod': current_datetime.time().strftime("%H:%M:%S"),

                'PO_userName': request.data['userName'],
                'PO_password': encrypt(request.data['password']),
                'PO_userType': "officer",

                'PO_email': request.data['email'],
                'PO_phone': request.data['phone'],

                'PO_address': {
                    'house': request.data['house'],
                    'street': request.data['street'],
                    'barangay': request.data['barangay'],
                    'country': request.data['country'],
                    'postal': request.data['postal']
                },
                'currentLogs': {},
                'logs_data': {}
            }

            serializer = POfficerSerializer(data=po_data)

            if serializer.is_valid():
                serializer.save()
                print(serializer.data)
                # #Kailangan instance ng User hehehehehe
                # user = User.objects.get(username=serializer.data.get('PO_userName'),
                #                         password=serializer.data.get('PO_password'))
                # user.set_password(serializer.data.get('PO_password'))
                # user.save()
                # token = Token.objects.create(user=user)
                # #'token': token.key in data
                return JsonResponse({'data': 'successfully created'},
                                    status=status.HTTP_201_CREATED)
            else:
                return JsonResponse(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        else:
            return JsonResponse({'Error': 'Password must be at least 7 characters'}, status=status.HTTP_403_FORBIDDEN)
    else:
        return JsonResponse({'Error': 'Password did not match'}, status=status.HTTP_403_FORBIDDEN)


@api_view(['GET'])
def officer(request, officer_id):

    if request.method == 'GET':
        if POfficer.objects.filter(PO_id=officer_id).exists():
            data = POfficer.objects.get(PO_id=officer_id)
            serializer = OfficerListSerializer(data)
            return JsonResponse(serializer.data, status=status.HTTP_200_OK)
        else:
            return JsonResponse({"status": "not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
def officer_list(request):

    if request.method == 'GET':
        data = POfficer.objects.all()
        serializer = OfficerListSerializer(data, many=True)
        return JsonResponse(serializer.data, safe=False, status=status.HTTP_200_OK)


@api_view(['POST'])
def officer_login(request):
    # permission_classes = [IsAuthenticated]
    if request.method == 'POST':
        user = request.data["username"]
        passw = request.data["password"]

        if user != " " or passw != " ":
            if POfficer.objects.filter(PO_userName=user).exists():
                officer = POfficer.objects.get(PO_userName=user)
                if verify(passw, officer.PO_password):
                    return JsonResponse({'auth': 'access granted',
                                         'name': officer.PO_firstName + " " + officer.PO_lastName,
                                         'username': officer.PO_userName,
                                         },
                                        status=status.HTTP_201_CREATED)
                else:
                    return JsonResponse({'auth': 'incorrect password'}, status=status.HTTP_401_UNAUTHORIZED)
            else:
                return JsonResponse({'auth': 'Username Not Found'}, status=status.HTTP_401_UNAUTHORIZED)
        else:
            return JsonResponse({'auth': 'Empty Fields'}, status=status.HTTP_403_FORBIDDEN)


