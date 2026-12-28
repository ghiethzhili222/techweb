from rest_framework import viewsets

from accountapp.serialzers import doctorSerializer, specialtySerializer
from .models import Doctor, Speciality

class specialtyViewSet(viewsets.ModelViewSet):
    queryset = Speciality.objects.all()
    serializer_class = specialtySerializer 
class doctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = doctorSerializer