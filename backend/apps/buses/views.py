from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Bus,BusAssignment
from .serializers import (
    BusListSerializer,
    BusRegistrationSerializer,
    BusResponseSerializer,
    BusAssignmentSerializer
)


class BusListAPIView(APIView):
    def get(self, request):
        buses = Bus.objects.all()
        serializer = BusListSerializer(buses, many=True)

        return Response(
            {
                "success": True,
                "message": "Bus list fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )


class BusRegistrationAPIView(APIView):
    def post(self, request):
        serializer = BusRegistrationSerializer(data=request.data)

        if serializer.is_valid():
            bus = serializer.save()

            response_serializer = BusResponseSerializer(bus)

            return Response(
                {
                    "success": True,
                    "message": "Bus registered successfully.",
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


class BusDetailAPIView(APIView):
    def get(self, request, pk):
        try:
            bus = Bus.objects.get(pk=pk)
        except Bus.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Bus not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = BusResponseSerializer(bus)

        return Response(
            {
                "success": True,
                "message": "Bus details fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )


class BusUpdateAPIView(APIView):
    def put(self, request, pk):
        try:
            bus = Bus.objects.get(pk=pk)
        except Bus.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Bus not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = BusRegistrationSerializer(
            bus,
            data=request.data,
            partial=True,
        )

        if serializer.is_valid():
            bus = serializer.save()

            response_serializer = BusResponseSerializer(bus)

            return Response(
                {
                    "success": True,
                    "message": "Bus updated successfully.",
                    "data": response_serializer.data,
                },
                status=status.HTTP_200_OK,
            )

        return Response(
            {
                "success": False,
                "message": "Validation failed.",
                "errors": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )


class BusDeleteAPIView(APIView):
    def delete(self, request, pk):
        try:
            bus = Bus.objects.get(pk=pk)
        except Bus.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Bus not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        bus.delete()

        return Response(
            {
                "success": True,
                "message": "Bus deleted successfully.",
            },
            status=status.HTTP_200_OK,
        )
        
class BusAssignmentListAPIView(APIView):
    def get(self, request):
        assignments = BusAssignment.objects.select_related("bus", "route")

        serializer = BusAssignmentSerializer(assignments, many=True)

        return Response({
            "success": True,
            "message": "Bus assignments fetched successfully.",
            "data": serializer.data
        }, status=status.HTTP_200_OK)


class BusAssignmentCreateAPIView(APIView):
    def post(self, request):
        serializer = BusAssignmentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "success": True,
                "message": "Bus assigned successfully.",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "success": False,
            "message": "Validation failed.",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class BusAssignmentDetailAPIView(APIView):
    def get(self, request, pk):
        assignment = get_object_or_404(BusAssignment, pk=pk)

        serializer = BusAssignmentSerializer(assignment)

        return Response({
            "success": True,
            "message": "Bus assignment fetched successfully.",
            "data": serializer.data
        }, status=status.HTTP_200_OK)


class BusAssignmentUpdateAPIView(APIView):
    def put(self, request, pk):
        assignment = get_object_or_404(BusAssignment, pk=pk)

        serializer = BusAssignmentSerializer(
            assignment,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response({
                "success": True,
                "message": "Bus assignment updated successfully.",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        return Response({
            "success": False,
            "message": "Validation failed.",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class BusAssignmentDeleteAPIView(APIView):
    def delete(self, request, pk):
        assignment = get_object_or_404(BusAssignment, pk=pk)

        assignment.delete()

        return Response({
            "success": True,
            "message": "Bus assignment deleted successfully."
        }, status=status.HTTP_200_OK)


