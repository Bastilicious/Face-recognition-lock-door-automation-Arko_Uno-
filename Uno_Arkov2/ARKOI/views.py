from rest_framework.decorators import api_view
from django.shortcuts import redirect


@api_view(['GET'])
def default_view(request):
    return redirect('https://www.youtube.com/watch?v=xVWeRnStdSA')
