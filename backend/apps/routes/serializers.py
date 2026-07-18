from rest_framework import serializers

from .models import Route, RouteStop
from apps.busstops.models import BusStop


class RouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Route
        fields = "__all__"

    def validate_route_number(self, value):
        queryset = Route.objects.filter(route_number__iexact=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError("Route number already exists.")

        return value 
    
class RouteStopSerializer(serializers.ModelSerializer):
    class Meta:
        model = RouteStop
        fields = "__all__"

    def validate(self, attrs):
        route = attrs.get("route")
        bus_stop = attrs.get("bus_stop")
        stop_order = attrs.get("stop_order")

        route_stop = RouteStop.objects.filter(route=route)

        if self.instance:
            route_stop = route_stop.exclude(pk=self.instance.pk)

        if route_stop.filter(bus_stop=bus_stop).exists():
            raise serializers.ValidationError({
                "bus_stop": "This bus stop already exists in this route."
            })

        if route_stop.filter(stop_order=stop_order).exists():
            raise serializers.ValidationError({
                "stop_order": "This stop order already exists in this route."
            })

        return attrs
    
class RouteDetailSerializer(serializers.ModelSerializer):
    stops = serializers.SerializerMethodField()

    class Meta:
        model = Route
        fields = [
            "id",
            "route_number",
            "route_name",
            "is_active",
            "stops",
        ]

    def get_stops(self, obj):
        route_stops = obj.route_stops.select_related("bus_stop").all()

        return [
            {
                "stop_order": route_stop.stop_order,
                "stop_name": route_stop.bus_stop.stop_name,
                "latitude": route_stop.bus_stop.latitude,
                "longitude": route_stop.bus_stop.longitude,
            }
            for route_stop in route_stops
        ]

class BusScheduleSerializer(serializers.ModelSerializer):

    class Meta:
        model = BusSchedule
        fields = "__all__"

    def validate(self, attrs):

        if attrs["first_bus"] >= attrs["last_bus"]:
            raise serializers.ValidationError({
                "last_bus": "Last bus time must be after first bus time."
            })

        return attrs
    
