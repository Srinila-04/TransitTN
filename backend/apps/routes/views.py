from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Route,RouteStop
from .serializers import RouteSerializer,RouteStopSerializer,RouteDetailSerializer


class RouteListAPIView(APIView):
    def get(self, request):
        routes = Route.objects.all()
        serializer = RouteSerializer(routes, many=True)

        return Response({
            "success": True,
            "message": "Routes fetched successfully.",
            "data": serializer.data
        }, status=status.HTTP_200_OK)


class RouteCreateAPIView(APIView):
    def post(self, request):
        serializer = RouteSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "success": True,
                "message": "Route created successfully.",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "success": False,
            "message": "Validation failed.",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class RouteDetailAPIView(APIView):
    def get(self, request, pk):
        route = get_object_or_404(Route, pk=pk)

        serializer = RouteSerializer(route)

        return Response({
            "success": True,
            "message": "Route fetched successfully.",
            "data": serializer.data
        }, status=status.HTTP_200_OK)
        
class RouteWithStopsAPIView(APIView):
    def get(self, request, pk):
        route = get_object_or_404(Route, pk=pk)

        serializer = RouteDetailSerializer(route)

        return Response({
            "success": True,
            "message": "Route details fetched successfully.",
            "data": serializer.data
        }, status=status.HTTP_200_OK)



class RouteUpdateAPIView(APIView):
    def put(self, request, pk):
        route = get_object_or_404(Route, pk=pk)

        serializer = RouteSerializer(route, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "success": True,
                "message": "Route updated successfully.",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        return Response({
            "success": False,
            "message": "Validation failed.",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class RouteDeleteAPIView(APIView):
    def delete(self, request, pk):
        route = get_object_or_404(Route, pk=pk)

        route.delete()

        return Response({
            "success": True,
            "message": "Route deleted successfully."
        }, status=status.HTTP_200_OK)
        
class RouteStopListAPIView(APIView):
    def get(self, request):
        route_stops = RouteStop.objects.select_related("route", "bus_stop")

        serializer = RouteStopSerializer(route_stops, many=True)

        return Response({
            "success": True,
            "message": "Route stops fetched successfully.",
            "data": serializer.data
        })


class RouteStopCreateAPIView(APIView):
    def post(self, request):
        serializer = RouteStopSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "success": True,
                "message": "Route stop created successfully.",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "success": False,
            "message": "Validation failed.",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class RouteStopDetailAPIView(APIView):
    def get(self, request, pk):
        route_stop = get_object_or_404(RouteStop, pk=pk)

        serializer = RouteStopSerializer(route_stop)

        return Response({
            "success": True,
            "message": "Route stop fetched successfully.",
            "data": serializer.data
        })


class RouteStopUpdateAPIView(APIView):
    def put(self, request, pk):
        route_stop = get_object_or_404(RouteStop, pk=pk)

        serializer = RouteStopSerializer(route_stop, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "success": True,
                "message": "Route stop updated successfully.",
                "data": serializer.data
            })

        return Response({
            "success": False,
            "message": "Validation failed.",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class RouteStopDeleteAPIView(APIView):
    def delete(self, request, pk):
        route_stop = get_object_or_404(RouteStop, pk=pk)

        route_stop.delete()

        return Response({
            "success": True,
            "message": "Route stop deleted successfully."
        })
        
