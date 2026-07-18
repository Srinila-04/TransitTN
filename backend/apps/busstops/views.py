from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import BusStop
from .serializers import (
    BusStopListSerializer,
    BusStopRegistrationSerializer,
    BusStopResponseSerializer,
)


class BusStopListAPIView(APIView):
    def get(self, request):
        bus_stops = BusStop.objects.all()

        serializer = BusStopListSerializer(
            bus_stops,
            many=True,
        )

        return Response(
            {
                "success": True,
                "message": "Bus stops fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )


class BusStopRegistrationAPIView(APIView):
    def post(self, request):
        serializer = BusStopRegistrationSerializer(
            data=request.data
        )

        if serializer.is_valid():
            bus_stop = serializer.save()

            response_serializer = BusStopResponseSerializer(
                bus_stop
            )

            return Response(
                {
                    "success": True,
                    "message": "Bus stop created successfully.",
                    "data": response_serializer.data,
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


class BusStopDetailAPIView(APIView):
    def get(self, request, pk):
        bus_stop = get_object_or_404(BusStop, pk=pk)

        serializer = BusStopResponseSerializer(bus_stop)

        return Response(
            {
                "success": True,
                "message": "Bus stop fetched successfully.",
                "data": serializer.data,
            }
        )


class BusStopUpdateAPIView(APIView):
    def put(self, request, pk):
        bus_stop = get_object_or_404(BusStop, pk=pk)

        serializer = BusStopRegistrationSerializer(
            bus_stop,
            data=request.data,
            partial=True,
        )

        if serializer.is_valid():
            bus_stop = serializer.save()

            response_serializer = BusStopResponseSerializer(
                bus_stop
            )

            return Response(
                {
                    "success": True,
                    "message": "Bus stop updated successfully.",
                    "data": response_serializer.data,
                }
            )

        return Response(
            {
                "success": False,
                "message": "Validation failed.",
                "errors": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )


class BusStopDeleteAPIView(APIView):
    def delete(self, request, pk):
        bus_stop = get_object_or_404(BusStop, pk=pk)

        bus_stop.delete()

        return Response(
            {
                "success": True,
                "message": "Bus stop deleted successfully.",
            }
        )
        
