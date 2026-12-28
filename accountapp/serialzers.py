from rest_framework import serializers
from .models import Doctor, Speciality

class specialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = Speciality
        fields = '__all__'
class doctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'