from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Trip,LiveLocation,ServiceAlert
from .serializers import TripSerializer, LiveLocationSerializer, ServiceAlertSerializer
from django.utils import timezone

class StartTripAPIView(APIView):

    def post(self, request):

        serializer = TripSerializer(data=request.data)

        if serializer.is_valid():

            trip = serializer.save(status="running")

            return Response(
                {
                    "success": True,
                    "message": "Trip started successfully.",
                    "data": TripSerializer(trip).data,
                },
                status=status.HTTP_201_CREATED,
            )

        return Response(
            {
                "success": False,
                "message": "Validation failed.",
                "errors": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

from django.utils import timezone


class EndTripAPIView(APIView):

    def post(self, request, pk):

        trip = get_object_or_404(Trip, pk=pk)

        if trip.status == "completed":
            return Response(
                {
                    "success": False,
                    "message": "Trip is already completed."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if trip.status == "cancelled":
            return Response(
                {
                    "success": False,
                    "message": "Cancelled trip cannot be completed."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        trip.status = "completed"
        trip.end_time = timezone.now()
        trip.save()

        return Response(
            {
                "success": True,
                "message": "Trip completed successfully.",
                "data": TripSerializer(trip).data
            },
            status=status.HTTP_200_OK
        )

class UpdateLiveLocationAPIView(APIView):

    def post(self, request):

        trip_id = request.data.get("trip")

        trip = get_object_or_404(Trip, pk=trip_id)

        if trip.status != "running":
            return Response(
                {
                    "success": False,
                    "message": "Location can only be updated for a running trip."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        location = LiveLocation.objects.filter(trip=trip).first()

        if location:
            serializer = LiveLocationSerializer(
                location,
                data=request.data,
                partial=True
            )
        else:
            serializer = LiveLocationSerializer(
                data=request.data
            )

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "Live location updated successfully.",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "success": False,
                "message": "Validation failed.",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )
        
class LiveLocationDetailAPIView(APIView):

    def get(self, request, trip_id):

        location = get_object_or_404(
            LiveLocation,
            trip_id=trip_id
        )

        serializer = LiveLocationSerializer(location)

        return Response(
            {
                "success": True,
                "message": "Live location fetched successfully.",
                "data": serializer.data
            }
        )
        
class LiveLocationListAPIView(APIView):

    def get(self, request):

        locations = LiveLocation.objects.select_related(
            "trip",
            "trip__assignment",
            "trip__assignment__bus",
            "trip__assignment__route"
        )

        serializer = LiveLocationSerializer(
            locations,
            many=True
        )

        return Response(
            {
                "success": True,
                "message": "Live locations fetched successfully.",
                "data": serializer.data
            }
        )

class TripDetailAPIView(APIView):

    def get(self, request, pk):

        trip = get_object_or_404(Trip, pk=pk)

        serializer = TripSerializer(trip)

        return Response(
            {
                "success": True,
                "message": "Trip fetched successfully.",
                "data": serializer.data,
            }
        )


class ActiveTripAPIView(APIView):

    def get(self, request):

        trips = Trip.objects.filter(status="running")

        serializer = TripSerializer(trips, many=True)

        return Response(
            {
                "success": True,
                "message": "Active trips fetched successfully.",
                "data": serializer.data,
            }
        )
        
class ServiceAlertListAPIView(APIView):

    def get(self, request):

        alerts = ServiceAlert.objects.select_related(
            "route"
        ).order_by("-created_at")

        serializer = ServiceAlertSerializer(
            alerts,
            many=True
        )

        return Response(
            {
                "success": True,
                "message": "Service alerts fetched successfully.",
                "data": serializer.data
            }
        )

class ServiceAlertCreateAPIView(APIView):

    def post(self, request):

        serializer = ServiceAlertSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "Service alert created successfully.",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "success": False,
                "message": "Validation failed.",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )
        
class ServiceAlertUpdateAPIView(APIView):

    def put(self, request, pk):

        alert = get_object_or_404(
            ServiceAlert,
            pk=pk
        )

        serializer = ServiceAlertSerializer(
            alert,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "Service alert updated successfully.",
                    "data": serializer.data
                }
            )

        return Response(
            {
                "success": False,
                "message": "Validation failed.",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )
        
class ServiceAlertDeleteAPIView(APIView):

    def delete(self, request, pk):

        alert = get_object_or_404(
            ServiceAlert,
            pk=pk
        )

        alert.delete()

        return Response(
            {
                "success": True,
                "message": "Service alert deleted successfully."
            }
        )
        
