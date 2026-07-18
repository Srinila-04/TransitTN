from rest_framework import serializers
from .models import Bus, BusAssignment


class BusListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bus
        fields = "__all__"


class BusResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bus
        fields = "__all__"


class BusRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bus
        fields = [
            "bus_number",
            "registration_number",
            "bus_name",
            "capacity",
            "status",
        ]

    def validate_bus_number(self, value):
        if Bus.objects.filter(bus_number=value).exists():
            raise serializers.ValidationError("Bus number already exists.")
        return value

    def validate_registration_number(self, value):
        if Bus.objects.filter(registration_number=value).exists():
            raise serializers.ValidationError("Registration number already exists.")
        return value

    def create(self, validated_data):
        return Bus.objects.create(**validated_data)
    

class BusAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusAssignment
        fields = "__all__"

    def validate(self, attrs):
        bus = attrs.get("bus")
        is_active = attrs.get("is_active", True)

        assignments = BusAssignment.objects.filter(bus=bus, is_active=True)

        if self.instance:
            assignments = assignments.exclude(pk=self.instance.pk)

        if is_active and assignments.exists():
            raise serializers.ValidationError({
                "bus": "This bus already has an active assignment."
            })

        return attrs
    
