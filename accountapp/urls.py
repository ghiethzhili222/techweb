from django.urls import path
from .views import (
    adddoctorview,
    detail_doctor,
    detail_patient,
    home,
    listDoctorsView,
    listpatientsView,
    mesrdv,
    deleterdvview,
    logoutView,
    patientcreationview,
    updaterdvview,
)
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('doctors/', listDoctorsView.as_view(), name='listDoctors'),
    path('doctors/<int:id>/', detail_doctor, name='detailDoctor'),
    path('doctors/list/', listDoctorsView.as_view(), name='listDoctorsView'),
    path('doctors/add/', adddoctorview.as_view(), name='adddoctor'),
    path('patients/<int:user_id>/rdv/', mesrdv.as_view(), name='mesrdv'),
    path('patients/', listpatientsView.as_view(), name='listpatients'),
    path('patients/<int:id>/', detail_patient, name='detailPatient'),
    path('patients/list/', listpatientsView.as_view(), name='listpatientsView'),
    path('rdv/<int:pk>/update/', updaterdvview.as_view(), name='updaterdv'),
    path('rdv/<int:pk>/delete/', deleterdvview.as_view(), name='deleterdv'),
    path('login/', auth_views.LoginView.as_view(template_name='account/login.html'), name='login'),
    path('logout/', logoutView.as_view(), name='logout'),
    path('logout/confirm/', auth_views.LogoutView.as_view(template_name='account/logout_confirm.html'), name='logout_confirm'),
    path('patients/add/', patientcreationview.as_view(), name='addpatient'),
    path('patients/register/', patientcreationview.as_view(), name='register'),
]