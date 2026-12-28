from rest_framework import serializers
from .models import Speciality

class specialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = Speciality
        fields = '__all__'