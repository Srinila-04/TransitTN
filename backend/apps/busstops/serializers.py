from rest_framework import serializers
from .models import BusStop


class BusStopListSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusStop
        fields = "__all__"


class BusStopResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusStop
        fields = "__all__"


class BusStopRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusStop
        fields = [
            "stop_name",
            "latitude",
            "longitude",
            "is_active",
        ]

    def validate_stop_name(self, value):
        queryset = BusStop.objects.filter(stop_name__iexact=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "Bus stop already exists."
            )

        return value

    def create(self, validated_data):
        return BusStop.objects.create(**validated_data)