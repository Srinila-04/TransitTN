from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from haversine import haversine, Unit
from apps.busstops.models import BusStop
from apps.routes.models import Route, RouteStop
from apps.operations.models import Trip, LiveLocation
from django.shortcuts import get_object_or_404


class SearchRouteAPIView(APIView):

    def get(self, request):

        source = request.GET.get("source")
        destination = request.GET.get("destination")

        if not source or not destination:
            return Response(
                {
                    "success": False,
                    "message": "source and destination are required."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        source_stops = RouteStop.objects.filter(
            bus_stop_id=source
        ).select_related("route", "bus_stop")

        results = []

        for source_stop in source_stops:

            destination_stop = RouteStop.objects.filter(
                route=source_stop.route,
                bus_stop_id=destination
            ).first()

            if not destination_stop:
                continue

            if source_stop.stop_order >= destination_stop.stop_order:
                continue

            running_trip = Trip.objects.filter(
                assignment__route=source_stop.route,
                status="running"
            ).select_related(
                "assignment",
                "assignment__bus"
            ).first()

            results.append(
                {
                    "route_id": source_stop.route.id,
                    "route_number": source_stop.route.route_number,
                    "route_name": source_stop.route.route_name,
                    "source_stop": source_stop.bus_stop.stop_name,
                    "destination_stop": destination_stop.bus_stop.stop_name,
                    "running_bus": (
                        running_trip.assignment.bus.bus_number
                        if running_trip else None
                    ),
                    "trip_status": (
                        running_trip.status
                        if running_trip else "No Active Trip"
                    ),
                }
            )

        return Response(
            {
                "success": True,
                "message": "Routes fetched successfully.",
                "data": results
            },
            status=status.HTTP_200_OK
        )
        
class RouteDetailAPIView(APIView):

    def get(self, request, route_id):

        route = get_object_or_404(Route, pk=route_id)

        stops = RouteStop.objects.filter(
            route=route
        ).select_related("bus_stop").order_by("stop_order")

        running_trip = Trip.objects.filter(
            assignment__route=route,
            status="running"
        ).select_related(
            "assignment",
            "assignment__bus"
        ).first()

        live_location = None

        if running_trip:
            live_location = LiveLocation.objects.filter(
                trip=running_trip
            ).first()

        stop_list = []

        for stop in stops:

            stop_list.append({
                "order": stop.stop_order,
                "stop_name": stop.bus_stop.stop_name,
                "latitude": stop.bus_stop.latitude,
                "longitude": stop.bus_stop.longitude,
            })

        response = {
            "route_id": route.id,
            "route_number": route.route_number,
            "route_name": route.route_name,
            "stops": stop_list,
            "running_bus": None,
            "trip_status": "No Active Trip",
            "live_location": None,
        }

        if running_trip:

            response["running_bus"] = running_trip.assignment.bus.bus_number
            response["trip_status"] = running_trip.status

            if live_location:
                response["live_location"] = {
                    "latitude": live_location.latitude,
                    "longitude": live_location.longitude,
                    "speed": live_location.speed,
                    "updated_at": live_location.updated_at,
                }

        return Response(
            {
                "success": True,
                "message": "Route details fetched successfully.",
                "data": response,
            },
            status=status.HTTP_200_OK,
        )
        
class ETAAPIView(APIView):

    def get(self, request):

        trip_id = request.GET.get("trip")
        stop_id = request.GET.get("stop")

        if not trip_id or not stop_id:

            return Response(
                {
                    "success": False,
                    "message": "trip and stop are required."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        trip = get_object_or_404(Trip, pk=trip_id)

        location = LiveLocation.objects.filter(trip=trip).first()

        if not location:
            return Response(
                {
                    "success": False,
                    "message": "Live location is not available for this trip."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        stop = get_object_or_404(
            BusStop,
            pk=stop_id
        )

        bus_location = (
            float(location.latitude),
            float(location.longitude)
        )

        stop_location = (
            float(stop.latitude),
            float(stop.longitude)
        )

        distance = haversine(
            bus_location,
            stop_location,
            unit=Unit.KILOMETERS
        )

        speed = float(location.speed)

        if speed <= 0:
            eta = None
        else:
            eta = round((distance / speed) * 60)

        return Response(
            {
                "success": True,
                "message": "ETA calculated successfully.",
                "data": {
                    "trip": trip.id,
                    "bus_stop": stop.stop_name,
                    "distance_km": round(distance, 2),
                    "speed_kmph": speed,
                    "eta_minutes": eta
                }
            }
        )
        
