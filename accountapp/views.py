from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from django.urls import reverse, reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LogoutView
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from appointmentapp.forms import appointmentForm as AppointmentForm
from accountapp.models import Doctor, Patient
from appointmentapp.models import appointment as Appointment
from .forms import inscriptionForm
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request, name='world'):
    return HttpResponse(f"hello {name}")

@login_required
def ListDoctors(request):
    doctors = Doctor.objects.all()
    return render(request, 'account/liste.html', {'doctors': doctors})

class listDoctorsView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = 'account/liste.html'
    context_object_name = 'doctors'

class adddoctorview(LoginRequiredMixin, CreateView):
    model = Doctor
    template_name = 'account/adddoctor.html'
    fields = '__all__'
    success_url = reverse_lazy('listDoctorsView')
        
@login_required
def detail_doctor(request, id):
    doctor = get_object_or_404(Doctor, pk=id)
    list_appointments = doctor.appointments.all()
    return render(request, 'account/detail_doctor.html', {'doctor': doctor, 'appointments': list_appointments})

class listpatientsView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'account/listepatient.html'
    context_object_name = 'patients'

@login_required
def detail_patient(request, id):
    patient = get_object_or_404(Patient, pk=id)
    return render(request, 'account/detail_patient.html', {'patient': patient})

class mesrdv(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'account/rdvbypatient.html'
    context_object_name = 'appointments'
    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor') 
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class updaterdvview(LoginRequiredMixin, UpdateView):
    model = Appointment
    #fields = ['appointment_date', 'status']
    form_class = AppointmentForm
    template_name = 'account/updaterdvview.html'

    def get_success_url(self):
        return reverse('mesrdv', kwargs={'user_id': self.object.patient_id})


class deleterdvview(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'account/deleterdv.html'

    def get_success_url(self):
        return reverse('mesrdv', kwargs={'user_id': self.object.patient_id})


class logoutView(LogoutView):
    http_method_names = ['get', 'post', 'options']

    def get(self, request, *args, **kwargs):
        return render(request, 'account/logout_confirm.html')

class patientcreationview(LoginRequiredMixin, CreateView):
    model = Patient
    template_name = 'account/patientcreation.html'
    fields = '__all__'
    success_url = reverse_lazy('listpatientsView')
