from django.urls import path

from .views import *

urlpatterns = [
    path("", BusListAPIView.as_view(), name="bus-list"),
    path("register/", BusRegistrationAPIView.as_view(), name="bus-register"),
    path("<int:pk>/", BusDetailAPIView.as_view(), name="bus-detail"),
    path("<int:pk>/update/", BusUpdateAPIView.as_view(), name="bus-update"),
    path("<int:pk>/delete/", BusDeleteAPIView.as_view(), name="bus-delete"),
    
    path("assignments/", BusAssignmentListAPIView.as_view(), name="bus-assignment-list"),
    path("assignments/create/", BusAssignmentCreateAPIView.as_view(), name="bus-assignment-create"),
    path("assignments/<int:pk>/", BusAssignmentDetailAPIView.as_view(), name="bus-assignment-detail"),
    path("assignments/<int:pk>/update/", BusAssignmentUpdateAPIView.as_view(), name="bus-assignment-update"),
    path("assignments/<int:pk>/delete/", BusAssignmentDeleteAPIView.as_view(), name="bus-assignment-delete"),
]