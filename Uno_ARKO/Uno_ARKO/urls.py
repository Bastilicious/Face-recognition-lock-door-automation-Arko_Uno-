"""
URL configuration for Uno_ARKO project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .Views import LogsViews, UnitViews, ArkUserView
from . import views

urlpatterns = [
    path('', views.default_view),

    path('users', ArkUserView.users_list),  # GET
    path('users_registration', ArkUserView.registration),  # POST
    path('users/<str:user_id>', ArkUserView.users),  # GET
    path('imahe/<str:user_id>', ArkUserView.imahe_user),  # GET
    path('users_login', ArkUserView.user_login),  # POST

    path('units', UnitViews.units_list),  # GET
    path('units_add_list', UnitViews.units_add_list),  # POST
    path('stat/<str:lu_unit_no>', UnitViews.unit_status),  # GET
    path('<str:unit_id>', UnitViews.up_door_status),  # PUT
]
