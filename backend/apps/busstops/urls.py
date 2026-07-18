from django.urls import path
from .views import BusStopListAPIView, BusStopRegistrationAPIView, BusStopDetailAPIView, BusStopUpdateAPIView, BusStopDeleteAPIView

urlpatterns = [
    path("", BusStopListAPIView.as_view(), name="bus-stop-list"),
    path("register/", BusStopRegistrationAPIView.as_view(), name="bus-stop-register"),
    path("<int:pk>/", BusStopDetailAPIView.as_view(), name="bus-stop-detail"),
    path("<int:pk>/update/", BusStopUpdateAPIView.as_view(), name="bus-stop-update"),
    path("<int:pk>/delete/", BusStopDeleteAPIView.as_view(), name="bus-stop-delete"),
]