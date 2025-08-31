from rest_framework import serializers

from .models import Url
from nanoid import generate # type: ignore

class UrlSerializer(serializers.ModelSerializer):
    shortId = serializers.CharField(read_only=True)  # generated automatically
    class Meta:
        model = Url
        fields = "__all__"
    
    def create(self, validated_data):
        # generate a unique shortId
        validated_data['shortId'] = generate(size=6)
        return super().create(validated_data)

    def validate_redirectURL(self, value):
        if not value.startswith(('http://', 'https://')):
            raise serializers.ValidationError("URL must start with http:// or https://")
        return value