from rest_framework import serializers

class SecureCreateSerializer(serializers.Serializer):
    ciphertext = serializers.CharField()