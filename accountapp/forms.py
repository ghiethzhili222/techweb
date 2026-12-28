from django import forms
from .models import Patient

class inscriptionForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['username', 'first_name', 'last_name', 'email', 'national_id', 'phone', 'birth_date']
        labels = {'national_id': 'Numéro de la carte nationale'}
        widgets = {'birth_date': forms.DateInput(attrs={'type': 'date'})}