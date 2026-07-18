from django.urls import path

from .views import *

urlpatterns = [
    path(
        "search/",
        SearchRouteAPIView.as_view(),
        name="passenger-search"
    ),
    path("routes/<int:route_id>/", RouteDetailAPIView.as_view(), name="passenger-route-detail"),
    path("eta/", ETAAPIView.as_view(), name="passenger-eta"),
]