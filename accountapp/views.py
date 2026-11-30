from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from accountapp.models import Doctor    
# Create your views here.
def home(request, name='world'):
    return HttpResponse(f"hello {name}")
def ListDoctors(request):
    doctors = Doctor.objects.all()
    return render(request, 'account/liste.html', {'doctors': doctors})
class listDoctorsView(ListView):
    model = Doctor
    template_name = 'account/liste.html'
    context_object_name = 'doctors'

class adddoctorview(CreateView):
    model = Doctor
    template_name = 'account/adddoctor.html'
    fields = '__all__'
    success_url = reverse_lazy('listDoctorsView')
        
def detail_doctor(request, id):
    doctor = get_object_or_404(Doctor, pk=id)
    list_appointments = doctor.appointments.all()
    return render(request, 'account/detail_doctor.html', {'doctor': doctor, 'appointments': list_appointments})