from django.urls import path

from .views import *

urlpatterns = [
    path("start/", StartTripAPIView.as_view(), name="trip-start"),
    path("active/", ActiveTripAPIView.as_view(), name="trip-active"),
    path("<int:pk>/", TripDetailAPIView.as_view(), name="trip-detail"),
    path("end/<int:pk>/", EndTripAPIView.as_view(), name="trip-end"),
    
    path("location/update/", UpdateLiveLocationAPIView.as_view(), name="live-location-update"),
    path("location/<int:trip_id>/", LiveLocationDetailAPIView.as_view(), name="live-location-detail"),
    path("location/", LiveLocationListAPIView.as_view(), name="live-location-list"),
    
    path("alerts/", ServiceAlertListAPIView.as_view(), name="alert-list"),
    path("alerts/create/", ServiceAlertCreateAPIView.as_view(), name="alert-create"),
    path("alerts/<int:pk>/update/", ServiceAlertUpdateAPIView.as_view(), name="alert-update"),
    path("alerts/<int:pk>/delete/", ServiceAlertDeleteAPIView.as_view(), name="alert-delete"),
]