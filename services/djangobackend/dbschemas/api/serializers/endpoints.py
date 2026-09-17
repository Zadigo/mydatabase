
from rest_framework import serializers

from endpoints.api.serializers import PublicApiEndpointSerializer


class DatabaseSchemaEndpointsSerializer(serializers.Serializer):
    public_endpoints = PublicApiEndpointSerializer(
        many=True,
        read_only=True,
        source='publicapiendpoint_set'
    )
