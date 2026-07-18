from rest_framework import serializers

from .models import Trip,LiveLocation,ServiceAlert


class TripSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trip
        fields = "__all__"

    def validate(self, attrs):
        assignment = attrs.get("assignment")

        active_trip = Trip.objects.filter(
            assignment=assignment,
            status__in=["scheduled", "running"]
        )

        if self.instance:
            active_trip = active_trip.exclude(pk=self.instance.pk)

        if active_trip.exists():
            raise serializers.ValidationError({
                "assignment": "This bus already has an active trip."
            })

        return attrs
    
class LiveLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = LiveLocation
        fields = "__all__"
        
class ServiceAlertSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceAlert
        fields = "__all__"

    def validate(self, attrs):

        start = attrs.get("start_date")
        end = attrs.get("end_date")

        if start > end:
            raise serializers.ValidationError({
                "end_date": "End date must be greater than or equal to start date."
            })

        return attrs
    
