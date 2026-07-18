from django.db import models
from apps.routes.models import Route


class Bus(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("maintenance", "Maintenance"),
        ("breakdown", "Breakdown"),
        ("inactive", "Inactive"),
    ]

    bus_number = models.CharField(max_length=20, unique=True)
    registration_number = models.CharField(max_length=20, unique=True)
    bus_name = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.bus_number


class BusAssignment(models.Model):
    bus = models.ForeignKey(
        Bus,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    assigned_date = models.DateField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["bus"],
                condition=models.Q(is_active=True),
                name="unique_active_bus_assignment",
            )
        ]

    def __str__(self):
        return f"{self.bus.bus_number} → {self.route.route_number}"