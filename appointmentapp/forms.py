




from django import forms
from .models import appointment as Appointment


class appointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['appointment_date', 'reason']
        labels = {
            'appointment_date': 'Date du rendez-vous',
            'reason': 'Raison du rendez-vous',
        }
        widgets = {
            'appointment_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
            'reason': forms.Textarea(attrs={'rows': 4}),
        }