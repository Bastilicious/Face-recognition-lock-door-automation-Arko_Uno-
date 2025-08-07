from django.urls import path
from . import views

urlpatterns = [
    path('', views.default_view),

    path('officer', views.officer_list), #GET
    path('officer_registration', views.officer_registration), #POST
    path('officer/<str:officer_id>', views.officer), #GET
    path('officer_login', views.officer_login), #POST

    path('units', views.units_list), #GET
    path('units_add_list', views.units_add_list), #POST
    path('stat/<str:lu_unit_no>', views.unit), #GET
    path('<str:unit_id>', views.up_door_status), #PUT
    
    ]
