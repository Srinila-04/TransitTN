from django.db import models

from apps.buses.models import BusAssignment
from apps.routes.models import Route


class Trip(models.Model):

    STATUS_CHOICES = [
        ("scheduled", "Scheduled"),
        ("running", "Running"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    assignment = models.ForeignKey(
        BusAssignment,
        on_delete=models.CASCADE,
        related_name="trips"
    )

    start_time = models.DateTimeField()

    end_time = models.DateTimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="scheduled"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return (
            f"{self.assignment.bus.bus_number} - "
            f"{self.assignment.route.route_number}"
        )
        
class LiveLocation(models.Model):
    trip = models.OneToOneField(
        Trip,
        on_delete=models.CASCADE,
        related_name="live_location"
    )

    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )

    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )

    speed = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.trip.assignment.bus.bus_number} Location"
    
class ServiceAlert(models.Model):

    ALERT_TYPES = [
        ("maintenance", "Maintenance"),
        ("diversion", "Route Diversion"),
        ("delay", "Delay"),
        ("cancelled", "Cancelled"),
        ("general", "General"),
    ]

    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name="service_alerts"
    )

    title = models.CharField(max_length=150)

    message = models.TextField()

    alert_type = models.CharField(
        max_length=20,
        choices=ALERT_TYPES,
        default="general"
    )

    start_date = models.DateField()

    end_date = models.DateField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.route.route_number} - {self.title}"
