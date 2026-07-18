from django.db import models

from apps.busstops.models import BusStop


class Route(models.Model):
    route_number = models.CharField(max_length=20, unique=True)
    route_name = models.CharField(max_length=150)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.route_number} - {self.route_name}"


class RouteStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name="route_stops")
    bus_stop = models.ForeignKey(BusStop, on_delete=models.CASCADE, related_name="route_stops")
    stop_order = models.PositiveIntegerField()

    class Meta:
        ordering = ["stop_order"]

        constraints = [
            models.UniqueConstraint(
                fields=["route", "bus_stop"],
                name="unique_route_bus_stop",
            ),
            models.UniqueConstraint(
                fields=["route", "stop_order"],
                name="unique_route_stop_order",
            ),
        ]
        
class BusSchedule(models.Model):
    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name="schedules"
    )

    first_bus = models.TimeField()

    last_bus = models.TimeField()

    frequency_minutes = models.PositiveIntegerField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.route.route_number
    
