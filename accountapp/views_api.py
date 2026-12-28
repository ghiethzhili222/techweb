from rest_framework import viewsets

from accountapp.serialzers import specialtySerializer
from .models import Speciality

class specialtyViewSet(viewsets.ModelViewSet):
    queryset = Speciality.objects.all()
    serializer_class = specialtySerializer 