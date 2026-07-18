from django.urls import path
from .views import *

urlpatterns = [
    path("register/", UserRegistrationAPIView.as_view(), name="user-register"),
    path("login/", UserLoginAPIView.as_view(), name="user-login"),
    path("me/", UserProfileAPIView.as_view(), name="user-profile"),
    
]