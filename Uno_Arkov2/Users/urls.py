from django.urls import path
from . import views

urlpatterns = [
    path('addoffice', views.add_office),  # POST
    path('createvoucher', views.create_voucher),  # POST
    path('registration/<str:voucher>', views.registration),  # POST
    path('officer_approval', views.officer_approval),  # POST
    path('verifyemail/<str:token>', views.verify_email),  # PUT, GET
    path('accountverification', views.account_verification),  # POST
    path('accountverify', views.account_verify),  # PUT
    path('<str:action>/verification', views.verification),  # POST
    path('<str:action>/verify', views.verify),  # POST, PUT
    path('changepassword/<str:token>', views.change_password),  # PUT
    path('users/<str:username>', views.users),  # GET
    path('imahe/<str:username>', views.imahe),  # GET
    path('users', views.users_list),  # GET
]

