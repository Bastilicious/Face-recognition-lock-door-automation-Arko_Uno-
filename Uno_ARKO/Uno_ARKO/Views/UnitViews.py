# Http Responses
from django.http import JsonResponse
from rest_framework import status
from rest_framework.decorators import api_view

# Models and serializers
from Uno_ARKO.Serializers.UnitsSerializers import UnitListSerializer, UnitStatusSerializer, UpdateUnitSerializer, LockUnits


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

        serializer = UnitListSerializer(data=units)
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
        serializer = UnitListSerializer(units, many=True)
        return JsonResponse(serializer.data, safe=False)
    else:
        return JsonResponse(data={'Method': 'not allowed'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)


@api_view(['GET'])
def unit_status(request, lu_unit_no):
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
            serializer = UnitStatusSerializer(data, data=request.data)
            if serializer.is_valid():
                serializer.save()
            return JsonResponse({'data': 'Updated'}, status=status.HTTP_200_OK)
        else:
            return JsonResponse({'data': 'no data exist'}, status=status.HTTP_404_NOT_FOUND)

