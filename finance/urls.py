from django.urls import path
from .views import *

urlpatterns = [
    path("profile/", show_profile, name="profile"),
    path("create_tranzactions/", create_tranz, name="create_tranzactions"),
    
]
