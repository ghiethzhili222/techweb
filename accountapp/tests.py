from datetime import date
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from appointmentapp.models import appointment
from .models import Doctor, Patient


class PatientListViewTests(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create(
            username='jane',
            password='unused',
            first_name='Jane',
            last_name='Doe',
            email='jane@example.com',
            national_id='12345678',
            phone='87654321',
            birth_date=date(1990, 1, 1),
        )
        self.client.force_login(self.patient)

    def test_account_pages_redirect_anonymous_users_to_login(self):
        doctor = Doctor.objects.create(
            username='doctor',
            password='unused',
            licence_number='ABC123',
            phone='12345678',
        )
        appointment_instance = appointment.objects.create(
            reason='Consultation',
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=self.patient,
        )
        protected_urls = [
            reverse('doctors-template'),
            reverse('listDoctors'),
            reverse('detailDoctor', args=[doctor.pk]),
            reverse('listDoctorsView'),
            reverse('adddoctor'),
            reverse('mesrdv', args=[self.patient.pk]),
            reverse('listpatients'),
            reverse('detailPatient', args=[self.patient.pk]),
            reverse('listpatientsView'),
            reverse('updaterdv', args=[appointment_instance.pk]),
            reverse('deleterdv', args=[appointment_instance.pk]),
            reverse('addpatient'),
            reverse('register'),
        ]
        self.client.logout()

        for url in protected_urls:
            with self.subTest(url=url):
                response = self.client.get(url)

                self.assertEqual(response.status_code, 302)
                self.assertTrue(
                    response.url.startswith(f'{reverse("login")}?next=')
                )

    def test_patient_list_links_to_patient_details(self):
        response = self.client.get(reverse('listpatients'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'account/listepatient.html')
        self.assertContains(
            response,
            f'href="{reverse("detailPatient", args=[self.patient.pk])}"',
        )

    def test_patient_detail_displays_patient_information(self):
        response = self.client.get(
            reverse('detailPatient', args=[self.patient.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'account/detail_patient.html')
        self.assertContains(response, 'Jane')
        self.assertContains(response, 'Doe')
        self.assertContains(response, 'jane@example.com')
        self.assertContains(response, '12345678')
        self.assertContains(response, '87654321')

    def test_unknown_patient_returns_404(self):
        response = self.client.get(reverse('detailPatient', args=[999]))

        self.assertEqual(response.status_code, 404)

    def test_patient_appointments_page_displays_matching_appointments(self):
        doctor = Doctor.objects.create(
            username='doctor',
            password='unused',
            licence_number='ABC123',
            phone='12345678',
        )
        appointment.objects.create(
            reason='Consultation',
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=self.patient,
        )

        response = self.client.get(reverse('mesrdv', args=[self.patient.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'account/rdvbypatient.html')
        self.assertContains(response, 'jane')
        self.assertContains(response, 'doctor')
        self.assertContains(response, 'Consultation')

    def test_appointment_update_saves_fields_and_returns_to_patient_appointments(self):
        doctor = Doctor.objects.create(
            username='doctor',
            password='unused',
            licence_number='ABC123',
            phone='12345678',
        )
        appointment_instance = appointment.objects.create(
            reason='Consultation',
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=self.patient,
        )
        new_appointment_date = timezone.now() + timedelta(days=2)

        response = self.client.post(
            reverse('updaterdv', args=[appointment_instance.pk]),
            {
                'appointment_date': new_appointment_date.strftime('%Y-%m-%d %H:%M:%S'),
                'reason': 'Updated consultation',
            },
        )

        appointment_instance.refresh_from_db()
        self.assertRedirects(
            response,
            reverse('mesrdv', args=[self.patient.pk]),
        )
        self.assertEqual(appointment_instance.reason, 'Updated consultation')
        self.assertEqual(
            appointment_instance.appointment_date.replace(microsecond=0),
            new_appointment_date.replace(microsecond=0),
        )

    def test_delete_appointment_requires_confirmation_and_returns_to_patient_list(self):
        doctor = Doctor.objects.create(
            username='doctor',
            password='unused',
            licence_number='ABC123',
            phone='12345678',
        )
        appointment_instance = appointment.objects.create(
            reason='Consultation',
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=self.patient,
        )
        delete_url = reverse('deleterdv', args=[appointment_instance.pk])

        response = self.client.get(delete_url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'account/deleterdv.html')
        self.assertTrue(
            appointment.objects.filter(pk=appointment_instance.pk).exists()
        )

        response = self.client.post(delete_url)

        self.assertRedirects(
            response,
            reverse('mesrdv', args=[self.patient.pk]),
        )
        self.assertFalse(
            appointment.objects.filter(pk=appointment_instance.pk).exists()
        )

    def test_login_page_renders_form(self):
        response = self.client.get(reverse('login'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'account/login.html')
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')

    def test_logout_clears_session_and_redirects_home(self):
        self.client.force_login(self.patient)

        response = self.client.post(reverse('logout'))

        self.assertRedirects(response, reverse('home'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_logout_get_shows_confirmation_without_ending_session(self):
        self.client.force_login(self.patient)

        response = self.client.get(reverse('logout'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'account/logout_confirm.html')
        self.assertIn('_auth_user_id', self.client.session)
