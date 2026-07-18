from django.urls import path
from .views import *

urlpatterns = [
    path("", RouteListAPIView.as_view(), name="route-list"),
    path("create/", RouteCreateAPIView.as_view(), name="route-create"),
    path("<int:pk>/", RouteDetailAPIView.as_view(), name="route-detail"),
    path("<int:pk>/update/", RouteUpdateAPIView.as_view(), name="route-update"),
    path("<int:pk>/delete/", RouteDeleteAPIView.as_view(), name="route-delete"),
    
    
    path("stops/", RouteStopListAPIView.as_view(), name="route-stop-list"),
    path("stops/create/", RouteStopCreateAPIView.as_view(), name="route-stop-create"),
    path("stops/<int:pk>/", RouteStopDetailAPIView.as_view(), name="route-stop-detail"),
    path("stops/<int:pk>/update/", RouteStopUpdateAPIView.as_view(), name="route-stop-update"),
    path("stops/<int:pk>/delete/", RouteStopDeleteAPIView.as_view(), name="route-stop-delete"),
    path("<int:pk>/stops/", RouteWithStopsAPIView.as_view(), name="route-with-stops"),
]