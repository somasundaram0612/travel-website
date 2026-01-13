from . models import *
from rest_framework import serializers


class DestinationSerializers(serializers.ModelSerializer):
    Destination_img = serializers.ImageField(required=False)

    class Meta:
        model = Destination
        fields = '__all__'

