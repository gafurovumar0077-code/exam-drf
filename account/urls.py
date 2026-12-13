from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path("registrate/", registrate, name='registrate'),
    path("login_user/", login_user, name='login_user'),
    path("logout_user/", logout_user, name='logout_user'),
    path("change_password/", change_password, name='change_password')
]
