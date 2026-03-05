from rest_framework import serializers
from .models import Sabrita

class SabritaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sabrita
        fields = '__all__'