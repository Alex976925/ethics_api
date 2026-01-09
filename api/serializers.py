from rest_framework import serializers

class ReporterSerializer(serializers.Serializer):
    relationship_to_company = serializers.CharField()
    country = serializers.CharField()

class OffenderSerializer(serializers.Serializer):
    name = serializers.CharField()
    position = serializers.CharField(required=False, allow_blank=True)
    department = serializers.CharField(required=False, allow_blank=True)

class PeopleSerializer(serializers.Serializer):
    offender = OffenderSerializer()

class IncidentSerializer(serializers.Serializer):
    type = serializers.CharField()
    description = serializers.CharField()
    approximate_date = serializers.CharField(required=False, allow_blank=True)
    is_ongoing = serializers.BooleanField(required=False)

class EvidenceSerializer(serializers.Serializer):
    has_evidence = serializers.BooleanField()
    description = serializers.CharField(required=False, allow_blank=True)

class LocationSerializer(serializers.Serializer):
    city = serializers.CharField(required=False, allow_blank=True)
    work_related = serializers.BooleanField(required=False)

class IncidentReportSerializer(serializers.Serializer):
    date = serializers.DateTimeField(required=False)
    anonymous = serializers.BooleanField()
    channel = serializers.ChoiceField(choices=["web", "phone", "email"])
    reporter = ReporterSerializer()
    people = PeopleSerializer()
    incident = IncidentSerializer()
    location = LocationSerializer(required=False)
    evidence = EvidenceSerializer(required=False)
